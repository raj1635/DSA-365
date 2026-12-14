'''DSA Question 5: Count Even and Odd Numbers
Task: Count how many even numbers and odd numbers are present in the array'''
'''
arr = [12, 7, 5, 8, 20, 3, 11]

even = []
odd = []
for i in arr:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print(sum(even))
print(sum(odd))


even = 0
odd = 0

for i in arr:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print(even)
print(odd)'''

'''
DSA Question 6: Find the Sum of All Elements
Your task: Find the sum of all elements without using the built-in sum() function.'''

'''arr = [10, 20, 30, 40, 50]

add = 0
for i in arr:
    add += i
print(add)'''

'''
DSA Question 7: Check if a Number Exists in an Array
Task: Check whether target exists in the array without using the in operator.
'''

arr = [10, 20, 30, 40, 50]
target = 30

'''
for i in arr:
    if i == target :
        print("Target in list.")
    else:
        print("Target not in list.)"'''


for i in range(len(arr)):
    if arr[i] == target:
        print(i)
        