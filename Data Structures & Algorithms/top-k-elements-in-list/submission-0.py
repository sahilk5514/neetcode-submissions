class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        nums = list(sorted(nums))
        dic[nums[0]] = 1
        for num in range(1,len(nums)):
            if nums[num] in dic:
                if nums[num - 1] == nums[num]:
                    dic[nums[num]] += 1
                else:
                    continue
            else:
                dic[nums[num]] = 1

        data = sorted(dic.items(),key = lambda x :x[1],reverse = True)[:k]  
        models = [item[0] for item in data]
        return models