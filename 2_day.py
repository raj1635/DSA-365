'''DSA Question 2: Find the Smallest Number
Question: Given an array, find the smallest number without using the built-in min() function.'''
'''
arr = [10,20,30,40,50,60,1]

small = arr[0]

for i in range(len(arr)):
    if arr[i] < small:
        small = arr[i]
print(small)
'''
'''
DSA Question 3: Find the Second Largest Number
Given an array, find the second-largest number without using sort() or max().'''

arr = [10,40,60,70,30,80,75]

largest = float("-inf")
slargest = float("-inf")

for i in range (0,len(arr)):
    if arr[i] > largest:
        slargest = largest
        largest =arr[i]
    elif arr[i] > slargest and arr[i] != largest:
        slargest = arr[i]

print(slargest)