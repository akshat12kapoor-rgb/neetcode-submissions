class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        countdict = defaultdict(int)
        for num in nums:
            countdict[num] += 1
        return max(countdict, key=countdict.get) 
