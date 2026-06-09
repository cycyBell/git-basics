def test_pos_args(name, /, age, *, city):
    print(f"Name: {name}, Age: {age}, City: {city}")

test_pos_args("Alice", age=30, city="New York")

def test_args(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

test_args(1, 2, 3, a=4, b=5)
