class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i in nums:
            count[i] = count.get(i,0)+1
        
        freq = [[] for i in range(len(nums)+1)]
        for cnt, num in count.items():
            freq[num].append(cnt)
        
        res=[]
        for i in range(len(freq)-1, 0, -1):
            for f in freq[i]:
                res.append(f)
                if len(res)==k:
                    return res
        return res