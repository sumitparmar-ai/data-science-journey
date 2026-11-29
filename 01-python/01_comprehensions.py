# Q1. 1 se 50 tak ke numbers ke squares ki list banao, list comprehension se.
# Output: [1, 4, 9, 16, ..., 2500]

lst = []
for i in range(1,51):
    i = i*i
    lst.append(i)

print(lst)
# comprihension
lst = [x**2 for x in range(1,51)]

# Q2. nums = [12, 7, 3, 20, 15, 8, 9, 30] mein se sirf even numbers nikalo, comprehension se.
# Output: [12, 20, 8, 30]

nums = [12, 7, 3, 20, 15, 8, 9, 30]
lst1 = []
for i in nums:
    if i % 2 == 0:
        lst1.append(i)
   
print(lst1)
# comprihension
lst1 = [x for x in nums if x % 2 == 0]

# Q3. words = ["apple", "banana", "kiwi", "mango"] se dictionary banao {word: length}, dict comprehension se.
# Output: {'apple': 5, 'banana': 6, 'kiwi': 4, 'mango': 5}

# words = ["apple", "banana", "kiwi", "mango"]
# dict = {}
# for i in words:
#     a = len(i)
#     q = dict.fromkeys([i],a)

# print(q)

words = ["apple", "banana", "kiwi", "mango"]
word_len = {}
for i in words:
    word_len[i] = len(i)    # key = word, value = uski length

print(word_len)
# comprehension
word_len = {w: len(w) for w in words}

# Q4. nums = [3, 8, 12, 5, 20, 7] ko map aur lambda se double karo, phir filter se sirf wo rakho jo 10 se bade hon.
# Output: [16, 24, 40, 14]

nums = [3, 8, 12, 5, 20, 7] 
double_v = list(map(lambda x: x*2, nums)) 
print(double_v)

f = (list(filter(lambda s: s>10 , double_v)))
print(f)
# comprehension
double_v = [x*2 for x in nums]
f = [s for s in double_v if s > 10]
# Ek string se sirf vowels ki list nikalo.

text = "Data Science is Awesome"
vowels = "aeiouAEIOU"
result = []
for ch in text:
    if ch in vowels:
        result.append(ch)

print(result)
# comprehension
result = [ch for ch in text if ch in vowels]

# Question: 3x3 multiplication table matrix
# Q. Nested list comprehension se ek 3x3 multiplication table matrix banao, jisme row aur col ka product ho.

matrix = [ [i * j for j in range(1, 4)]  for i in range(1, 4) ]
# print(matrix)
# a = []
# for item in matrix:
#     if item == matrix[item-1][item-1]:
#         a.append(item)

# print(a)
# for diagonal 
a = []
for i in range(len(matrix)):
    a.append(matrix[i][i])

print(a)
# for anti diagonal
b = []
for i in range(len(matrix)):
    b.append(matrix[i][2-i])

print(b)

# comprehensions

matrix = [ [i * j for j in range(1, 4)]  for i in range(1, 4) ]
a = [matrix[i][i] for i in range(len(matrix))]
b = [matrix[i][2-i] for i in range(len(matrix))]



    


