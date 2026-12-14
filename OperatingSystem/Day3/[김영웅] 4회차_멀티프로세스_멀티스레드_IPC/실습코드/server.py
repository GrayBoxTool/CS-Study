import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5000))        # 주소 = IP + 포트
server.listen()
print("서버 대기 중...")

conn, addr = server.accept()            # 손님 올 때까지 기다림
data = conn.recv(1024).decode()
print("받음:", data, "from", addr)
conn.sendall(f"서버 응답: {data.upper()}".encode())
conn.close()
