
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d = {}
        e = {}
        for char in s:
            d[char] = d.get(char, 0) + 1
        for char in t:
            e[char] = e.get(char, 0) + 1

        return d == e