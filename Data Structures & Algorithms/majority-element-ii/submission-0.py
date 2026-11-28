class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        cand1 = None
        cand2 = None
        cnt1 = 0
        cnt2 = 0

        for x in nums:
            if x == cand1:
                cnt1 += 1
            elif x == cand2:
                cnt2 += 1
            elif cnt1 == 0:
                cand1 = x
                cnt1 = 1
            elif cnt2 == 0:
                cand2 = x
                cnt2 = 1
            else:
                cnt1 -= 1
                cnt2 -= 1

        c1 = 0
        c2 = 0
        for x in nums:
            if x == cand1:
                c1 += 1
            elif x == cand2:
                c2 += 1

        res = []
        limit = len(nums) // 3
        if c1 > limit:
            res.append(cand1)
        if c2 > limit:
            res.append(cand2)

        return res