class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        frequency = {}
        for n in nums:
            if n not in frequency:
                frequency[n] = 1
            else: 
                frequency[n] += 1
        buckets = [[] for _ in range(max(frequency.values()))]
        for f, n in frequency.items():
            buckets[n - 1].append(f)
        for bucket in reversed(buckets):
            if k > 0:
                res.extend(bucket)
                k -= len(bucket)
            else:
                break
        return res
