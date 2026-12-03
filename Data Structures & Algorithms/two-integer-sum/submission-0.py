class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        data = {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in data:
                return [data[needed], i]
            data[nums[i]] = i
        return None