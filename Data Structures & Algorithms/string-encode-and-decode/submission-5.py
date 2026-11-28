class Solution:

    def encode(self, strs: List[str]) -> str:
        joint = ""
        for s in strs:
            joint += str(len(s)) + "#" + s
        return joint

    def decode(self, s: str) -> List[str]:
        lst = []
        i = 0

        while i < len(s):
            j = i
            while s[j]!="#":
                j += 1

            lst.append(s[j+1:j+1+int(s[i:j])])
            i = j+1+int(s[i:j])
        return lst
