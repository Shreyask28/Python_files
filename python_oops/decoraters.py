def my_decorator(func):

    def wrapper():
        print("Function started")
        func()
        print("Function ended")

    return wrapper


@my_decorator
def greet():
    print("my name is Shreyas")


greet()