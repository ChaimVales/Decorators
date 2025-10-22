import time

#1
def my_Decorator(num):
    def wrapper():
        print("steart")
        num()
        print("end")
    return wrapper

@my_Decorator
def count():
    for i in range(10):
        print (i,end=" ")
    print()
    
count()

#2
def time_decorator(func):
    def wrapper():
        start_time = time.time()
        func()
        end_time = time.time()
        print (time.time())
        print ("time to run ",end_time - start_time)
    return wrapper

@time_decorator
def loop_in_5000():
    for i in range(5000):
        print(i,end=" ")
    print()

loop_in_5000()
        
#3
def Logging_Arguments(func):
    def wrapper(*args):
        print(*args)
        func()
    return wrapper

@Logging_Arguments
def loop_in_50():
    for i in range(50):
        print(i,end=" ")

loop_in_50("this is loop 50:","a","b")

#4
def Uppercase_Decorator(func):
    def wrapper(*name):
        if isinstance(*name,str):
            return func(*name).upper()
    return wrapper

@Uppercase_Decorator
def chence_text_low_to_upper(text):
    return text

print(chence_text_low_to_upper("haim"))   

#5
#כתוב דקורטור שסופר כמה פעמים נקראה פונקציה
def Count_Calls(func):
    counter = 0
    def wrapper():
        nonlocal counter
        counter += 1
        func()
        print(counter)
    return wrapper
            
@Count_Calls
def print_my_name():
    print("haim")

print_my_name()
print_my_name()

