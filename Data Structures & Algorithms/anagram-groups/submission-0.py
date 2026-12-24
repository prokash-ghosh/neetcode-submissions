class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        
        for word in strs:
            key = "".join(sorted(word))

            # Check whether key exists in dictionary
            if key in result:
            # If yes, add word to existing group
                result[key].append(word)
            # If no, create a new group
            else:
                result[key]=[word]
        return list(result.values())