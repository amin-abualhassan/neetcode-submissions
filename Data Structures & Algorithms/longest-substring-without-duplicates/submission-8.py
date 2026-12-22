class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window_set = set()
        l, h = 0, 0
        best = 0
        while h<len(s):
            if s[h] in window_set:
                window_set.remove(s[l])
                l+=1
            else:
                window_set.add(s[h])
                h+=1
            
            if len(window_set)>best:
                best = len(window_set)

        return best


        