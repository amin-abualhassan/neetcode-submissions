class Solution:
    def isIdentical(self, s, t):
        if s.keys() != t.keys():
            return False
        for k in s.keys():
            if s[k] != t[k]:
                return False
        return True

    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_dict = {}
        t_dict = {}
        for i in range(len(s)):
            
            if s[i] not in s_dict.keys():
                s_dict[s[i]] = 1
            else:
                s_dict[s[i]] = s_dict[s[i]] + 1

            if t[i] not in t_dict.keys():
                t_dict[t[i]] = 1
            else:
                t_dict[t[i]] = t_dict[t[i]] + 1
        return self.isIdentical(s_dict, t_dict)
        