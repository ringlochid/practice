class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        smap = defaultdict(list)
        for j in strs:
            sorted_word = "".join(sorted(j))
            smap[sorted_word].append(j)
        return list(smap.values())