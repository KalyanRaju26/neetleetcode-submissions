class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cntS, cntT = {},{}
        for i in s:
            cntS[i] = cntS.get(i,0)+1;
        for i in t:
            cntT[i] = cntT.get(i,0)+1;
        for i in cntS:
            if cntS[i]!=cntT.get(i,0):
                return False
        return True