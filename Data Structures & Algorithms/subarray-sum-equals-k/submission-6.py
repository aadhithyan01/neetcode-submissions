class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        curr_sum = 0
        count = 0
        for num in nums:
            print(num)
            curr_sum += num
            if (curr_sum-k) in seen:
                count += seen[curr_sum-k]
            
            if curr_sum not in seen:
                seen[curr_sum]=1
            else:
                seen[curr_sum] +=1
        return count