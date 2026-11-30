from typing import List

class Solution:
    def linearSearch(self, arr: List[int], target: int) -> int:
        n = len(arr)
        for i in range(n):
            if arr[i] == target:
                return i
        return -1

# Running it locally in VS Code
if __name__ == "__main__":
    sol = Solution()
    nums = [10, 25, 30, 45, 50]
    print(sol.linearSearch(nums, 30))  # Output: 2
    print(sol.linearSearch(nums, 99))  # Output: -1


# • Algorithm: LinearSearch(arr, n, target)
# • Input: A list arr of size n, and the value target to search for.
# • Output: Index of target if found, otherwise -1.
# • Steps:
# 	• Step 1: Start
# 	• Step 2: Set index i ← 0
# 	• Step 3: Repeat Steps 4 and 5 while i < n
# 	• Step 4: If arr[i] == target, then return i and go to Step 7
# 	• Step 5: Increment i ← i + 1
# 	• Step 6: Return -1 (target not found)
# 	• Step 7: Stop
