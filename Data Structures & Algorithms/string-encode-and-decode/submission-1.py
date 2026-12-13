class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''
        for s in strs:
            res += s + '`'
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        word = ''
        for c in range(len(s)):
            if s[c] == '`':
                res.append(word)
                word = ''
            else:
                word += s[c]
        return res