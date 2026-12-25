class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        ans = [0] * len(arr)
        cur_max = -1
        for i in range(len(arr)-1, -1, -1):
            ans[i] = cur_max
            cur_max = max(arr[i], cur_max)
        return ans