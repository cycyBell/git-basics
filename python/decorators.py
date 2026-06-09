import functools

def outer_function(message):
    def inner_function():
        print(f"Message from closure: {message}")
    return inner_function

closure_function = outer_function("Hello, closures!")
#closure_function()
# Output: Message from closure: Hello, closures!

def uppercase_decorator(function):
    def wrapper(name, occupation):
        result = function(name, occupation)
        return result.upper()
    return wrapper



def string_split(func):
    @functools.wraps(func)
    def wrapper(name, occupation):
        result = func(name, occupation)
        return result.split()
    return wrapper

@string_split
@uppercase_decorator
def greet_and_split(name, occupation):
    return f'Hello, {name}! You are a {occupation}.'

print(greet_and_split("Alice", "engineer"))


class CallCounter:
    def __init__(self, function):
        self.function = function
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Function {self.function.__name__} has been called {self.count} times.")
        return self.function(*args, **kwargs)

@CallCounter
def say_hello():
    print("Hello!")

say_hello()
say_hello()
# Output:
# Function say_hello has been called 1 times.
# Hello!
# Function say_hello has been called 2 times.
# Hello!