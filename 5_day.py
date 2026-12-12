'''Contains Duplicate
8 question
Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.
Input: nums = [1, 2, 3, 3]

Output: true''''''
nums = [1,2,3,3]

x = []
found = False
count = 0

while count < len(nums):
    if nums[count] in x:
        found = True
        break
    x.append(nums[count])
    count += 1

if found :
    print("It is True")
else:
    print("it is False")

print(x)
'''
'''
9 Question.
Given two strings s and t, return true if the two strings are anagrams of each other, otherwise return false.

Two strings are anagrams if they contain the same characters, with each character appearing the same number of times, regardless of order.

Input: s = "racecar", t = "carrace"

Output: true

Input: s = "jar", t = "jam"

Output: false'''

s = "racecar"
t = "carrace"

if len(s) != len(t):
    print(False)
else:
    for char in s:
        if s.count(char) != t.count(char):
            print(False)
            break
    else:
        print(True)
        