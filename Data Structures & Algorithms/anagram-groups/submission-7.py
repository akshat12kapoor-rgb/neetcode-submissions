class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1 = defaultdict(list)
        for str in strs:
            characterkey = [0]*26
            for char in str:
                characterkey[ord(char)-ord("a")] += 1
            dict1[tuple(characterkey)].append(str) 
        return list(dict1.values())    
        
            