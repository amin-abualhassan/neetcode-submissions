class Solution:

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counting_dict = {}

        for i in range(len(s)):
            counting_dict[s[i]] = counting_dict.get(s[i], 0) + 1
            counting_dict[t[i]] = counting_dict.get(t[i], 0) - 1
        
        for v in counting_dict.values():
            if v != 0: return False
        
        return True

