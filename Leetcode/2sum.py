class Solution(object):
    def twoSum(self, nums: list[int],target:int)-> list[int]:
         n = len(nums)
         for i in range(n - 1):
             for j in range(i+1,n-1):
                 if nums[i] + nums[j]==target:
                     return [i,j]

         return[]




sol = Solution()


result = sol.twoSum([2,7,11,15], 9)

print(result)

