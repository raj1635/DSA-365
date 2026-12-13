'''Top K Frequent Elements
Given an integer array nums and an integer k, return the k most frequent elements within the array.

The test cases are generated such that the answer is always unique.

You may return the output in any order.

Example 1:

Input: nums = [1,2,2,3,3,3], k = 2

Output: [2,3]
Example 2:

Input: nums = [7,7], k = 1

Output: [7]'''

nums = [1, 2, 2, 3, 3, 3]
k = 2

d = {}

# Count frequency
for num in nums:
    if num not in d:
        d[num] = 0
    d[num] += 1

# Sort numbers by frequency
sorted_nums = sorted(d, key=d.get, reverse=True)

# Get top k elements
result = sorted_nums[:k]

print(result)

