# universal_server.py
import socket
import os
import threading


def handle_client(conn, addr):
    print('connected:', addr)

    try:
        # Получаем режим работы
        mode = conn.recv(1024).decode('UTF-8')

        if mode == "UPLOAD":
            # Режим загрузки файла на сервер
            name_f = conn.recv(1024).decode('UTF-8')
            with open('sent/' + name_f, 'wb') as f:
                while True:
                    l = conn.recv(1024)
                    if not l:
                        break
                    f.write(l)
            print(f'File {name_f} received from client')

        elif mode == "DOWNLOAD":
            # Режим скачивания файла с сервера
            name_f = conn.recv(1024).decode('UTF-8')
            if os.path.exists('sent/' + name_f):
                conn.send(b"FILE_EXISTS")
                with open('sent/' + name_f, 'rb') as f:
                    while True:
                        l = f.read(1024)
                        if not l:
                            break
                        conn.send(l)
                print(f'File {name_f} sent to client')
            else:
                conn.send(b"FILE_NOT_EXISTS")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()


def start_server():
    if not os.path.exists('sent'):
        os.makedirs('sent')

    sock = socket.socket()
    ip = "localhost"
    port = 9999
    sock.bind((ip, port))
    sock.listen(10)
    print("Server started...")

    while True:
        conn, addr = sock.accept()
        client_thread = threading.Thread(target=handle_client, args=(conn, addr))
        client_thread.start()


if __name__ == "__main__":
    start_server()