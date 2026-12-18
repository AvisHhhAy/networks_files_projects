import os
import socket
import urllib.parse

WEBROOT = r"C:\NetworksPractice\webroot"
UPLOAD_DIR = os.path.join(WEBROOT, "uploads")  # תיקיית יעד לשמירת קבצים
HOST = "127.0.0.1"
PORT = 8080
HTTP_REQ_INDEX = 0

# creating folder id doesn't exist
os.makedirs(UPLOAD_DIR, exist_ok=True)


def calc_next(pack):
    if not pack:
        return 0
    num = int((pack.split("="))[1]) if len(pack) > 1 else 0
    return num + 1


def calc_area(pack):
    if not pack:
        return 0
    objects = pack.split("&")
    height, width = (objects[0].split("="))[1], (objects[1].split("="))[1]
    return int(height) * int(width)


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)
print(f"Server is listening on {HOST}:{PORT}...")


while True:
    client_socket, client_addr = server.accept()
    try:
        # 1.  receive the packet - headers, body
        raw_buffer = b""
        while b"\r\n\r\n" not in raw_buffer:
            chunk = client_socket.recv(4096)
            if not chunk:
                break
            raw_buffer += chunk

        if not raw_buffer or b"\r\n\r\n" not in raw_buffer:
            continue

        # 2. dividing the packet - headers, body)
        header_bytes, body_start = raw_buffer.split(b"\r\n\r\n", 1)
        http_headers = header_bytes.decode("utf-8", errors="ignore")

        print("New client connected")
        print(http_headers)

        splited_data = http_headers.split("\r\n")
        if not splited_data:
            continue

        request_line = splited_data[HTTP_REQ_INDEX].split(" ")
        if len(request_line) < 3:
            continue

        # 3. public variables for both methods
        method = request_line[0]
        url = request_line[1]
        version = request_line[2]

        parsed_url = urllib.parse.urlparse(url)
        route = parsed_url.path
        query_params = urllib.parse.parse_qs(parsed_url.query)  # מילון פרמטרים מפוענח

        # המרת כל ה-Headers למילון (עם מפתחות באותיות קטנות) לגישה נוחה
        headers_dict = {}
        for line in splited_data[1:]:
            if ":" in line:
                key, val = line.split(":", 1)
                headers_dict[key.strip().lower()] = val.strip()

        # ==========================================
        #  request handling GET
        # ==========================================
        if version == "HTTP/1.1" and method == "GET":
            print(url)
            url_parts = url.split("/")
            print(url_parts)

            if "calculate-" in url:
                clean_url = url.lstrip("/")
                pack = clean_url.split("?")

                task = pack[0]
                if task == "calculate-next":
                    content = str(calc_next(pack[1]))
                    content_length = len(content)
                    header = (
                        "HTTP/1.1 200 OK\r\n"
                        "Content-Type: text/plain; charset=utf-8\r\n"
                        f"Content-Length: {content_length}\r\n\r\n"
                    )
                    client_socket.send(header.encode())
                    client_socket.send(content.encode())

                elif task == "calculate-area":
                    content = str(calc_area(pack[1]))
                    content_length = len(content)
                    header = (
                        "HTTP/1.1 200 OK\r\n"
                        "Content-Type: text/plain; charset=utf-8\r\n"
                        f"Content-Length: {content_length}\r\n\r\n"
                    )
                    client_socket.send(header.encode())
                    client_socket.send(content.encode())

            else:
                if url == "/":
                    url = "/index.html"

                relative_path = url.lstrip("/").replace("/", os.sep)
                file_path = os.path.join(WEBROOT, relative_path)
                print("Looking for file:", file_path)

                if os.path.isfile(file_path):
                    with open(file_path, "rb") as req_html_file:
                        content = req_html_file.read()
                        content_length = len(content)

                    if file_path.endswith(".html"):
                        content_type = "text/html; charset=utf-8"
                    elif file_path.endswith((".jpg", ".jpeg")):
                        content_type = "image/jpeg"
                    elif file_path.endswith(".png"):
                        content_type = "image/png"
                    elif file_path.endswith(".gif"):
                        content_type = "image/gif"
                    elif file_path.endswith(".js"):
                        content_type = "text/javascript; charset=utf-8"
                    elif file_path.endswith(".css"):
                        content_type = "text/css"
                    elif file_path.endswith(".ico"):
                        content_type = "image/vnd.microsoft.icon"
                    else:
                        content_type = "application/octet-stream"

                    header = (
                        "HTTP/1.1 200 OK\r\n"
                        f"Content-Type: {content_type}\r\n"
                        f"Content-Length: {content_length}\r\n\r\n"
                    )
                    client_socket.send(header.encode())
                    client_socket.send(content)
                else:
                    not_found_body = b"<h1>404 Not Found</h1>"
                    header = (
                        "HTTP/1.1 404 Not Found\r\n"
                        "Content-Type: text/html; charset=utf-8\r\n"
                        f"Content-Length: {len(not_found_body)}\r\n\r\n"
                    )
                    client_socket.send(header.encode())
                    client_socket.send(not_found_body)

        # ==========================================
        # טיפול בבקשות POST
        # ==========================================
        elif version == "HTTP/1.1" and method == "POST":
            if route == "/upload":
                # שליפת שם הקובץ (כבר מפוענח לעברית בזכות parse_qs)
                raw_filename = query_params.get("file-name", ["uploaded_file"])[0]
                safe_filename = os.path.basename(raw_filename)
                save_path = os.path.join(UPLOAD_DIR, safe_filename)

                content_length = int(headers_dict.get("content-length", 0))
                bytes_received = len(body_start)

                print(f"Uploading '{safe_filename}' ({content_length} bytes)...")

                # כתיבת תחילת הקובץ שכבר התקבלה והמשך קריאה בלולאה
                with open(save_path, "wb") as f:
                    f.write(body_start)
                    while bytes_received < content_length:
                        to_read = min(65536, content_length - bytes_received)
                        chunk = client_socket.recv(to_read)
                        if not chunk:
                            break
                        f.write(chunk)
                        bytes_received += len(chunk)

                print(f"Saved successfully to: {save_path}")

                # החזרת תשובת אישור ללקוח
                response_body = b"OK"
                header = (
                    "HTTP/1.1 200 OK\r\n"
                    "Content-Type: text/plain; charset=utf-8\r\n"
                    f"Content-Length: {len(response_body)}\r\n\r\n"
                )
                client_socket.send(header.encode())
                client_socket.send(response_body)
            else:
                not_found_body = b"<h1>404 Not Found</h1>"
                header = (
                    "HTTP/1.1 404 Not Found\r\n"
                    "Content-Type: text/html; charset=utf-8\r\n"
                    f"Content-Length: {len(not_found_body)}\r\n\r\n"
                )
                client_socket.send(header.encode())
                client_socket.send(not_found_body)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        client_socket.close()
