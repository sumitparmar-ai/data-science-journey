# Generators Questions
# Q1.generator of number

def number_gen(n):
    for i in range(n):
        yield i

g = number_gen(10)
print(next(g))
print(next(g))
print(next(g))

# Q2. generator by multiplying by 2
def multiply(n):
    for i in range(n):
        yield i*2

m = multiply(10)
print(next(m))
print(next(m))
print(next(m))
print(next(m))