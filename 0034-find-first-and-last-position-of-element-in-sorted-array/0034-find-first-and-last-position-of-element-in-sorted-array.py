class Solution(object):
    def searchRange(self, nums, target):
        def findposition(isFirst):
            left, right = 0, len(nums) - 1
            position= -1
            while left <= right:
                mid= (left+right)//2
                if nums[mid] == target:
                    position=mid
                    if isFirst:
                        right=mid-1
                    else:
                        left=mid+1
                elif nums[mid] < target:
                    left=mid+1
                else:
                    right=mid-1
            return position
        first=findposition(True)
        last=findposition(False)
        return[first,last]

                
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        