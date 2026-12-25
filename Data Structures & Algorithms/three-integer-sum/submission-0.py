class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()

        nums.sort()

        for i in range(len(nums) - 2):
            left, right = i + 1, len(nums) - 1

            while left < right:

                target = -nums[i]

                total = nums[right] + nums[left]

                if total == target:
                    res.add((nums[i], nums[right], nums[left]))
                    left += 1
                    right -= 1
                elif total < target:
                    left += 1
                else:
                    right -= 1

        return [list(item) for item in res]