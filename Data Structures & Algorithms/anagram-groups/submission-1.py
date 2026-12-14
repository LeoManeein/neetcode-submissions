class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groupMap = defaultdict(list)
        for word in strs:
            groupMap[tuple(sorted(word))].append(word)
        return list(groupMap.values())