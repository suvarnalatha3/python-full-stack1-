def add(a, b):
    yield a + b
    yield a - b
    yield a * b

x = add(10, 20)
print(next(x))
print(next(x))
print(next(x))
