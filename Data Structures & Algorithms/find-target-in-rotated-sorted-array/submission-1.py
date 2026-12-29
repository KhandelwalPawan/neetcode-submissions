class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1

        while l<r:
            m = l + (r-l) // 2

            if nums[m] > nums[r]:
                l = m+1
            elif nums[m] < nums[r]:
                r = m

        mi = l

        if nums[mi] <= target <= nums[n-1]:
            l,r = mi, n-1
        elif mi > 0 and nums[0] <= target <= nums[mi-1]:
            l,r = 0, mi-1
        else:
            l, r = 0, n - 1

        while l <= r:
            m = l + (r-l) // 2

            if nums[m] == target:
                return m 
            elif target > nums[m]:
                l = m+1
            else:
                r = m-1

        return -1