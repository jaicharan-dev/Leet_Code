class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        groups = defaultdict(list)

        for word in strs:
            label = "".join(sorted(word))
            groups[label].append(word)
        
        return list(groups.values())