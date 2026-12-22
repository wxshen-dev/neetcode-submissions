class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        list1 = [0] * 26
        list2 = [0] * 26
        
        for i in range(len(s)):
            list1[ord(s[i]) - ord('a')]+=1
            list2[ord(t[i]) - ord('a')]+=1
        
        for i in range(26):
            if list1[i] != list2[i]:
                return False
        
        return True

