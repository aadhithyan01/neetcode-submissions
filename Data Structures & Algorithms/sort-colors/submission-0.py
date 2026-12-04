class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        newnums = []
        zerocnt = 0
        twocnt = 0
        for i in range(len(nums)):
            if nums[i] ==0:
                zerocnt +=1
            elif nums[i] ==2:
                twocnt +=1    
        print(zerocnt,twocnt)
        print([0]*zerocnt+[1]*(len(nums)-zerocnt-twocnt)+[2]*twocnt)
        nums[:] = [0]*zerocnt+[1]*(len(nums)-zerocnt-twocnt)+[2]*twocnt