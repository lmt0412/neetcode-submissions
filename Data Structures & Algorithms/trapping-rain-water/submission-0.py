class Solution:
    def trap(self, height: List[int]) -> int:
        if height == False:
            return 0
        
        ans = 0
        n = len(height)
        leftMax = [0] * n
        rightMax = [0] * n

        leftMax[0] = height[0]
        for i in range(1, n):
            leftMax[i] = max(height[i], leftMax[i-1])
        
        rightMax[n-1] = height[n-1]
        for j in range(n-2, -1, -1):
            rightMax[j] = max(height[j], rightMax[j+1])

        for i in range(n):
            ans += min(leftMax[i], rightMax[i]) - height[i]
        return ans
