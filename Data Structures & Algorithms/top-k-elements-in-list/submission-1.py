class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for num in nums:
            count[num]=count.get(num,0)+1
        
        freq = [[] for f in range(len(nums)+1)]
        for num, cnt in count.items():
            freq[cnt].append(num)

        res=[]
        for i in range(len(freq)-1, -1, -1):
            for f in freq[i]:
                res.append(f)
                if len(res)==k:
                    return res
        return res
                