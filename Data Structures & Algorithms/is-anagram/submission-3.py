class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = defaultdict(int)
        for i in range(len(s)):
            counts[s[i]] = counts[s[i]] + 1
            counts[t[i]] = counts[t[i]] - 1
        return all(count == 0 for count in counts.values())