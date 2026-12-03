class Solution(object):
    def __init__(self):
        self.ans=[]

    def backtrack(self,index, sum , nums,candidates):
        if sum==0:
            self.ans.append(nums[:])
            return

        if sum<0 or index==len(candidates):
            return

        nums.append(candidates[index])

        self.backtrack(index+1,sum-candidates[index],nums,candidates)

        nums.pop()

        for i in range(index+1 ,len(candidates)):
            if candidates[i]!=candidates[index]:
                self.backtrack(i, sum , nums,candidates)
                break
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()
        self.ans=[]
        self.backtrack(0,target,[],candidates)
        return  self.ans

        