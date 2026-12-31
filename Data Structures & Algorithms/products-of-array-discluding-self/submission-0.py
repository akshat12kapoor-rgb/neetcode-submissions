class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[1]*len(nums)
        postfix=[1]*len(nums)
        res = [1]*len(nums)
        prod = 1
        for i,num in enumerate(nums):
            prod = prod*num
            prefix[i] = prod
        prod = 1
        for i in range(len(nums)-1, 0, -1):
            prod = prod*nums[i]
            postfix[i] = prod
        res[0] = postfix[1]
        res[len(nums)-1] =prefix[-2]
        for i in range(1,len(nums)-1):
            res[i] = prefix[i-1]*postfix[i+1]
        return res   