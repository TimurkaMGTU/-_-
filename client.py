# universal_client.py
import socket
import easygui
import os


def upload_file(ip, port):
    """Загрузка файла на сервер"""
    try:
        sock = socket.socket()
        sock.connect((ip, port))

        # Выбираем файл
        file_path = easygui.fileopenbox(title="Select file to upload")
        if not file_path:
            return

        file_name = os.path.basename(file_path)

        # Отправляем режим и имя файла
        sock.send(b"UPLOAD")
        sock.send(bytes(file_name, encoding='UTF-8'))

        # Отправляем файл
        with open(file_path, 'rb') as f:
            while True:
                l = f.read(1024)
                if not l:
                    break
                sock.send(l)

        sock.close()
        easygui.msgbox(f"File {file_name} uploaded successfully!")

    except Exception as e:
        easygui.msgbox(f"Error: {e}")


def download_file(ip, port):
    """Скачивание файла с сервера"""
    try:
        sock = socket.socket()
        sock.connect((ip, port))

        # Запрашиваем имя файла
        file_name = easygui.enterbox("Enter file name to download:")
        if not file_name:
            return

        # Отправляем режим и имя файла
        sock.send(b"DOWNLOAD")
        sock.send(bytes(file_name, encoding='UTF-8'))

        # Получаем ответ
        response = sock.recv(1024)

        if response == b"FILE_EXISTS":
            # Выбираем место для сохранения
            save_path = easygui.filesavebox(title="Save file as", default=file_name)
            if save_path:
                with open(save_path, 'wb') as f:
                    while True:
                        l = sock.recv(1024)
                        if not l:
                            break
                        f.write(l)
                easygui.msgbox(f"File {file_name} downloaded successfully!")
        else:
            easygui.msgbox("File not found on server")

        sock.close()

    except Exception as e:
        easygui.msgbox(f"Error: {e}")


def main():
    ip = "localhost"
    port = 9999

    while True:
        choices = ["Upload file to server", "Download file from server", "Exit"]
        choice = easygui.buttonbox("Select operation:", choices=choices)

        if choice == "Upload file to server":
            upload_file(ip, port)
        elif choice == "Download file from server":
            download_file(ip, port)
        else:
            break


if __name__ == "__main__":
    main()