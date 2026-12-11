class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # zero, one, two = 0, 0, 0

        # for num in nums:
        #     if num == 0:
        #         nums[two] = 2
        #         nums[one] = 1
        #         nums[zero] = 0
        #         two += 1
        #         one += 1
        #         zero += 1
        #     elif num == 1:
        #         nums[two] = 2
        #         nums[one] = 1
        #         two += 1
        #         one += 1
        #     else:
        #         nums[two] = 2
        #         two += 1
        

        # dutch flag
        # it: divide the regin into three zone, zero, one, two where each indicate
        # next item's position of the region
        zero, one, two = 0, 0, len(nums) - 1
        while one <= two:
            if nums[one] == 0:
                nums[zero], nums[one] = nums[one], nums[zero]
                # of zero and one same position
                # increment both
                # otherwise btw zero and one all are 1
                one += 1
                zero += 1
            elif nums[one] == 1:
                one += 1
            else:
                nums[two], nums[one] = nums[one], nums[two]
                two -= 1
        # return nums


        