class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        res = 0
        left = 0

        cnt = 0
        maximum = max(nums)
        
        for right in range(len(nums)):
            if nums[right] == maximum:
                cnt += 1
            
            while cnt > k or (left <= right and cnt == k and nums[left] != maximum):
                if nums[left] == maximum:
                    cnt -= 1
                left += 1

            if cnt == k:
                res += left + 1

        return res
