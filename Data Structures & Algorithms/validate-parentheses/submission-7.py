class Solution:
    def isValid(self, s: str) -> bool:

        sl = list()

        comp = {
            ')':'(',
            ']':'[',
            '}':'{'
        }

        for ch in s:
            if ch in ['[', '{', '(']:
                sl.append(ch)
            elif (ch in [']', '}', ')']) and len(sl)>0 and comp[ch]==sl[-1]:
                sl.pop()
            else:
                return False

        return not bool(len(sl))
                