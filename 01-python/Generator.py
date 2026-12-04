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

# Q3. Return strings
def string():
    print("Hello")
    yield 1
    print("World")
    yield 2

s = string()
print(next(s))
print(next(s))

# Q4. Square generator
def square(n):
    for i in range(n):
        yield i*i

sq = square(5)
print(next(sq))
print(next(sq))
print(next(sq))
print(next(sq))
print(next(sq))

# Q5. Even number generator
def even_num(n):
    for i in range (n):
        if i % 2 == 0:
            yield i

e = even_num(10)
# print((even_num(10)))
# # print(next(even_num(10)))
# # print(next(even_num(10)))
print(next(e))
print(next(e))
print(next(e))
print(next(e))

