class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        count = {}
        if len(s) != len(t):
            return False
        
        for i, ltr in enumerate(s):
            count[ltr] = count.get(ltr, 0) + 1
        for j, ltr in enumerate(t):
            if ltr in count:
                count[ltr] -= 1
            else:
                return False
            if count[ltr] == 0:
                del count[ltr]
        
        if count:
            return False
        return True