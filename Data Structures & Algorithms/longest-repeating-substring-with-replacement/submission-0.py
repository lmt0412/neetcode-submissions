class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        ans = 0
        maxF = 0
        charDic = {}

        for r in range(len(s)):
            charDic[s[r]] = 1 + charDic.get(s[r],0)
            maxF = max(maxF, charDic[s[r]])

            while r - l + 1 - maxF > k:
                charDic[s[l]] -= 1
                l += 1
            ans = max(ans, r-l+1)
        return ans

