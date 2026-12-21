class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for num in nums:
            freq[num] += 1

        heap = []
        for key in freq.keys():
            heapq.heappush_max(heap, (freq[key], key))
        
        res = []
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])
        return res