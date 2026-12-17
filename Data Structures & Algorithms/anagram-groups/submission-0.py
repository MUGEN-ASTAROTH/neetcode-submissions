class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen_map = dict()
        for word in strs:
            
            count = [0] * 26

            for char in word:
                count[ord(char) - ord('a')] += 1
            
            key = tuple(count)

            if key not in seen_map:
                seen_map[key] = []
            
            seen_map[key].append(word)
        return list(seen_map.values())
