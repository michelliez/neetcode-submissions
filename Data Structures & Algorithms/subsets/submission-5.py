class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]
        subsets_wout_first = self.subsets(nums[1:])
        subsets_w_first = []
        for subset in subsets_wout_first:
            subsets_w_first.append([nums[0]] + subset)

        return subsets_wout_first + subsets_w_first