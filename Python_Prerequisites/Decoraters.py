def main_function(func):
    print("Decorators has been called an function will execute soon!")
    return func()

@main_function
def mine():
    print("I am calling function this calld mine")



def Argument_Decorator(x, y):
    print("come inside function, let me accept an function")
    def decorator(func):
        print("acccepted an function")
        func()
        for i in range(x):
            print( i**y)
    return decorator
            

@Argument_Decorator(5,2)
def say_hello():
    print("Hello world!")