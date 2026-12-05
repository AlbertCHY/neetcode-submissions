class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        l1 = l2 = -float("inf")
        s1 = s2 = float("inf")

        for i in range(len(nums)):
            if nums[i] > l1:
                l2 = l1
                l1 = nums[i]
            elif nums[i] > l2:
                l2 = nums[i]
            if nums[i] < s1:
                s2 = s1
                s1 = nums[i]
            elif nums[i] < s2:
                s2 = nums[i]

        return (l1 * l2) - (s1 * s2)