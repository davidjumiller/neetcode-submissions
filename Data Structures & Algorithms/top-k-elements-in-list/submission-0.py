from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency_buckets = [[] for _ in range(len(nums) + 1)]
        freq = Counter(nums)
        for num, count in freq.items():
            frequency_buckets[count].append(num)
        ans = []
        for bucket in reversed(frequency_buckets):
            if bucket:
                ans.extend(bucket)
            k -= len(bucket)
            if k <= 0:
                return ans