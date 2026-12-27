class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        emp = 0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] == nums[j]:
                    emp += 1
        if emp > 0:
            return True

        return False
            