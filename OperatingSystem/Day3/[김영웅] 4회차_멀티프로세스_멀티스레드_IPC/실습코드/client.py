import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 5000))     # 서버 주소로 연결
client.sendall("hello socket".encode())
print(client.recv(1024).decode())
client.close()
