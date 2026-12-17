from functools import reduce
d = {1: "Rama", 2: "Krishna", 3: "Gopal", 4: "Rambabu"}
result = reduce(lambda a, b: a + b, d.items())
print(result)
