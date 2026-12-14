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




nums = [5, 5, 5, 2, 2, 3]
k = 2

# Step 1: Count frequency
freq = {}

for num in nums:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print("Frequency:", freq)

# Step 2: Sort by frequency (highest first)
sorted_nums = sorted(freq, key=freq.get, reverse=True)

# Step 3: Get the top k elements
result = sorted_nums[:k]

print("Answer:", result)
