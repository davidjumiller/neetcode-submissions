class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for word in strs:
            a = [0] * 26
            for char in word:
                a[ord(char) - ord('a')] += 1
            if tuple(a) not in d:
                d[tuple(a)] = []
            d[tuple(a)].append(word)
        return list(d.values())