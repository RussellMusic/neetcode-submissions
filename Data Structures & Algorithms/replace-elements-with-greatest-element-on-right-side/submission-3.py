class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        new = arr
        for i in range(len(arr) - 1):
            new[i] = (max(arr[i + 1:]))
        new[-1] = -1
        return new