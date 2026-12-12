from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for _ in range(len(nums) + 1)]
        count = Counter(nums)

        for num, count in count.items():
            freq[count].append(num)
            
        ans = []
        for bucket in reversed(freq):
            if bucket:
                ans.extend(bucket)
            k -= len(bucket)
            if k <= 0:
                return ans