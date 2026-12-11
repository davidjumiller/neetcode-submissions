from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for word in strs:
            a = [0] * 26
            for char in word:
                a[ord(char) - ord('a')] += 1
            d[tuple(a)].append(word)
        return list(d.values())