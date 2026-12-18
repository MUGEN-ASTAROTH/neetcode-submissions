from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        
        for num, freq in frequency.items():
            buckets[freq].append(num)
        
        top_k = []
        
        for i in range(len(buckets) - 1, 0, -1):
            group = buckets[i]
            if not group:
                continue
            
            if len(top_k) == k:
                return top_k
            
            for num in group:
                top_k.append(num)
                if len(top_k) == k:
                    return top_k
        
        return top_k