sequence = ['g', 'e', 'e', 'j', 'i', 'o', 'p', 'r']
vowels = ['a', 'e', 'i', 'o', 'u']

result = filter(lambda i: i in vowels, sequence)
print(list(result))
