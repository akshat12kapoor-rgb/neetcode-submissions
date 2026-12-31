class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for str in strs:
            encoded += f"{len(str)}#{str}"
        return encoded


           
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        
        while i < len(s):
            # 1. Move j forward until we hit the '#' delimiter
            j = i
            while s[j] != "#":
                j += 1
            
            # 2. Extract the length of the next word
            length = int(s[i:j])
            
            # 3. Slice the word starting right after '#' (at j + 1)
            start = j + 1
            end = start + length
            res.append(s[start:end])
            
            # 4. Jump pointer i to the start of the next encoded block
            i = end
            
        return res