import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def count(n):              # 계산만 하는 작업 (CPU-bound)
    total = 0
    for i in range(n):
        total += i
    return total

if __name__ == "__main__":
    jobs = [10_000_000] * 4
    for name, Pool in [("스레드 4개", ThreadPoolExecutor), ("프로세스 4개", ProcessPoolExecutor)]:
        start = time.time()
        with Pool(max_workers=4) as pool:
            list(pool.map(count, jobs))
        print(f"{name}: {time.time() - start:.2f}초")
    start = time.time()
    for j in jobs: count(j)
    print(f"혼자 순서대로: {time.time() - start:.2f}초")
