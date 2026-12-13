class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        anagramMap = {}

        for string in strs:
            # setting key for same strings with same letter frequencies
            key = [0] * 26
            for letter in string:
                key[ord(letter) - ord('a')] += 1
            key_tuple = tuple(key)
            
            # Initialize the list if key is not present
            if key_tuple not in anagramMap:
                anagramMap[key_tuple] = []
            anagramMap[key_tuple].append(string)
        
        return list(anagramMap.values())
 