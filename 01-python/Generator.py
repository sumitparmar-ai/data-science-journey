# Generators Questions
# Q1.generator of number

def number_gen(n):
    for i in range(n):
        yield i

g = number_gen(10)
print(next(g))
print(next(g))
print(next(g))