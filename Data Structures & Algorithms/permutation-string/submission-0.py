class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        window = {}
        target = {}
        l, r = 0, 0
        for i in range(len(s1)):
            target[s1[i]] = target.get(s1[i],0) + 1

        while r < len(s2):
            window[s2[r]] = window.get(s2[r], 0) + 1

            if r - l + 1 > len(s1):
                window[s2[l]] -= 1
                if window[s2[l]] == 0:
                    del window[s2[l]]
                
                l += 1
            
            if window == target:
                return True
            
            r += 1

        return False
            