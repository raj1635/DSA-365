'''DSA Question 1: Find the Largest Number
Question: Given an array, find the largest number without using the built-in max() function.
arr = [10, 25, 8, 45, 12]'''

arr = [10, 25, 8, 45, 12]

largest = arr[0]

for i in range(len(arr)):
    if arr[i] > largest:
        largest = arr[i]

print(largest)