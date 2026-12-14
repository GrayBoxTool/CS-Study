import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def download(i):           # 기다리기만 하는 작업 (I/O-bound) 흉내
    time.sleep(1)
    return i

if __name__ == "__main__":
    for name, Pool in [("스레드 4개", ThreadPoolExecutor), ("프로세스 4개", ProcessPoolExecutor)]:
        start = time.time()
        with Pool(max_workers=4) as pool:
            list(pool.map(download, range(4)))
        print(f"{name}: {time.time() - start:.2f}초")
