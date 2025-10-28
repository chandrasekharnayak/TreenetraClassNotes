import threading
import time

def print_number():
    for i in range(5):
        print(f"Number :-{i}")
        time.sleep(2)



def print_letters():
    for i in 'ABCDE':
        print(f"Letters :- {i}")
        time.sleep(2)



#creat thread

t1 = threading.Thread(target=print_number)
t2 = threading.Thread(target=print_letters)

# #start threads
t1.start()
t2.start()
#
#
# #wait for both threads to complete
t1.join()
t2.join()

print('Both threads finished')