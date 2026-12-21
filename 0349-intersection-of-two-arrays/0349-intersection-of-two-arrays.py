class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:

        s = set(nums1)
        ans = []

        for num in nums2:
            if num in s:
                ans.append(num)
                s.remove(num)

        return ans
