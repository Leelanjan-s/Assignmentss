# 5) Write a Python class to find the three elements that sum to zero from a set of n real numbers. 
# Input array : [-25, -10, -7, -3, 2, 4, 8, 10] Output : [[-10, 2, 8], [-7, -3, 10]].
class addthree:
     def add_three(self, nums):
        nums.sort()
        result = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        result.append([nums[i], nums[j], nums[k]])
        return result   
obj = addthree()
print(obj.add_three([-25, -10, -7, -3, 2, 4, 8, 10]))