import threading

import  time

# В зависимости от номера запуска потока определяется время задержки в сек.
def worker(num):
    delay = {
                1: 5,
                2: 3,
                3: 1
             }
    time.sleep(delay[num])
    print(f"worker number {num}")


def main():
    threads = []
    for i in range(1, 4):
        t = threading.Thread(
                target=worker,
                args=(i,)
        )
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

if __name__ == '__main__':
    start = time.time()
    main()
    print(time.time() - start)