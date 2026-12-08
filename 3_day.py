'''DSA Question 4: Reverse an Array
Question: Given an array, reverse its elements without using the built-in reverse() function or slicing ([::-1]).'''

arr = [10, 20, 30, 40, 50]

new_list = []

for i in range(len(arr)-1,-1,-1):
    new_list.append(arr[i])
print(new_list)    