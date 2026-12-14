from multiprocessing import Process, Pipe
import os

def child(conn):
    msg = conn.recv()                       # 파이프에서 받기
    conn.send(f"자식({os.getpid()})이 받음: {msg}")
    conn.close()

if __name__ == "__main__":
    parent_end, child_end = Pipe()          # 관의 양쪽 끝
    p = Process(target=child, args=(child_end,))
    p.start()
    parent_end.send("안녕, 자식!")           # 파이프로 보내기
    print(parent_end.recv())
    p.join()
