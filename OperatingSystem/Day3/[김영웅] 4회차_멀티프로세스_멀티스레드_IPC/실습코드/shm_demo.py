from multiprocessing import Process, shared_memory

def child(name):
    shm = shared_memory.SharedMemory(name=name)   # 이름으로 같은 메모리에 연결
    shm.buf[0] = 99                                # 복사 없이 직접 씀
    shm.close()

if __name__ == "__main__":
    shm = shared_memory.SharedMemory(create=True, size=4)
    shm.buf[0] = 1
    print("자식 실행 전:", shm.buf[0])
    p = Process(target=child, args=(shm.name,))
    p.start(); p.join()
    print("자식 실행 후:", shm.buf[0])
    shm.close(); shm.unlink()                       # 다 쓰면 해제
