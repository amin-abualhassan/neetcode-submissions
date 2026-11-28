class Solution:
    def isPalindrome(self, s: str) -> bool:
        cl_str = ''.join( [ x.lower() for x in s if x.isalnum() ] )
        return cl_str == cl_str[::-1]
        