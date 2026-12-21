class Solution:
    def minSwaps(self, nums: List[int]) -> int:

        n = len(nums)
        k = sum(nums)

        if k == 0:
            return 0

        count = sum(nums[:k])
        max_ones = count

        for i in range(k, n + k - 1):

            count += nums[i % n]
            count -= nums[(i - k) % n]

            max_ones = max(max_ones, count)

        return k - max_ones