# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        ans = []
        for i in range(len(pairs)):
            cur = i - 1
            while cur >= 0 and pairs[cur].key > pairs[cur+1].key:
                temp = pairs[cur+1]
                pairs[cur+1] = pairs[cur]
                pairs[cur] = temp
                cur -= 1
            ans.append(pairs.copy())
        return ans