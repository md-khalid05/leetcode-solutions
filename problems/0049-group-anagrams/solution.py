class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        map = {}

        for s in strs:
            key = str(sorted(s))
            if key not in map:
                map[key] = list()
            map[key].append(s)
        return list(map.values())
        
