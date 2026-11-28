class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        strs_s = [''.join(sorted(sorted(s, key=len))) for s in strs]

        ll = list(zip(strs_s, strs))

        dict = {}

        for k,v in ll:
            if k in dict:
                dict[k].append(v)
            else:
                dict[k] = [v]
        
        return list((dict.values()))
        
                

        