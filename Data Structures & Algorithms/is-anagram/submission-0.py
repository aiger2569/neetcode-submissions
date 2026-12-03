from collections import Counter as c
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if c(s)==c(t):
            return True
        return False