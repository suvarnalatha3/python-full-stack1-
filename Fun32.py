ages = [10, 20, 30, 40, 50]

def function(n):
    return n + n

result = map(function, ages)
print(list(result))
