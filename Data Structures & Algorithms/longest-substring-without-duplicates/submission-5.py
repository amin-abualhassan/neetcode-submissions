class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s)<=1:
            return len(s)
        
        window_set = set()
        window_set.add(s[0])
        l, h = 0, 1
        best = 1
        while l<len(s) and h<len(s):
            if window_set and s[h] in window_set:
                window_set.remove(s[l])
                l+=1
                h = max(l, h)
            else:
                window_set.add(s[h])
                h+=1
            
            if len(window_set)>best:
                best = len(window_set)

        return best


        