class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        mq = deque() #our indices monotonic dec queue
        res = [] #result array

        l = 0

        for r in range(len(nums)):
            while mq and nums[mq[-1]] < nums[r]:
                mq.pop()
            mq.append(r)

            if l > mq[0]:
                mq.popleft()

            while r-l+1 >= k:
                res.append(nums[mq[0]])
                l += 1


        return res
        