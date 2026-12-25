class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        freq_map = defaultdict(list)
        for word in strs:
            list1 = [0]*26
            for char in word:
                list1[ord(char) - ord("a")] += 1
            freq_map[tuple(list1)].append(word)
        
        return list(freq_map.values())

