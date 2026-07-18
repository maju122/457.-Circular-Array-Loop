class Solution(object):
    def circularArrayLoop(self, nums):
        n = len(nums)

        def next_index(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue

            slow, fast = i, i
            direction = nums[i] > 0

            while True:
                slow = next_index(slow)
                if nums[slow] == 0 or (nums[slow] > 0) != direction:
                    break

                fast = next_index(fast)
                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break
                fast = next_index(fast)
                if nums[fast] == 0 or (nums[fast] > 0) != direction:
                    break

                if slow == fast:
                    if slow == next_index(slow):  # self-loop, invalid (k=1)
                        break
                    return True

            # mark every node on this failed path as visited
            j = i
            while nums[j] != 0 and (nums[j] > 0) == direction:
                nxt = next_index(j)
                nums[j] = 0
                j = nxt

        return False
