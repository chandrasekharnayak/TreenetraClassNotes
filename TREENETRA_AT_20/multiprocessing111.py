import multiprocessing
import time



def squre(n):
    print(f" squre of {n}:- {n*n}")
    time.sleep(1)


if __name__ =='__main__':
    numbers = [1,2,3,4]
    process = []

    for i in numbers:
        p = multiprocessing.Process(target = squre,args=(i,))
        process.append(p)
        p.start()

    for p in process:
        p.join()

    print('All process completed')
