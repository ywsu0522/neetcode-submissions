class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        head = 0
        p1 = 1
        p2 = len(nums) - 1
        while (p1 < p2):
            if (nums[p1] + nums[p2] == -nums[head]):
                result.append([nums[head], nums[p1], nums[p2]])
                larger = nums[p2]
                smaller = nums[p1]
                while (nums[p1] == smaller) and (p1 < p2):
                    p1 += 1
                while (nums[p2] == larger) and (p1 < p2):
                    p2 -= 1
            elif (nums[p1] + nums[p2] > -nums[head]):
                p2 -= 1
            else:
                p1 += 1

        prev = nums[head]
        for i in range(1, len(nums)):
            head = i
            if nums[head] == prev:
                continue
            prev = nums[head]

            p1 = head + 1
            p2 = len(nums) - 1
            while (p1 < p2):
                if (nums[p1] + nums[p2] == -nums[head]):
                    result.append([nums[head], nums[p1], nums[p2]])
                    larger = nums[p2]
                    smaller = nums[p1]
                    while (nums[p1] == smaller) and (p1 < p2):
                        p1 += 1
                    while (nums[p2] == larger) and (p1 < p2):
                        p2 -= 1
                elif (nums[p1] + nums[p2] > -nums[head]):
                    p2 -= 1
                else:
                    p1 += 1

        return result



