class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        n = mountainArr.length()

        low = 1
        high = n - 2
        while low < high:
            mid = (low + high) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                low = mid + 1
            else:
                high = mid
        peak = low

        low = 0
        high = peak
        while low <= high:
            mid = (low + high) // 2
            val = mountainArr.get(mid)
            if val == target:
                return mid
            elif val < target:
                low = mid + 1
            else:
                high = mid - 1

        low = peak + 1
        high = n - 1
        while low <= high:
            mid = (low + high) // 2
            val = mountainArr.get(mid)
            if val == target:
                return mid
            elif val > target:
                low = mid + 1
            else:
                high = mid - 1

        return -1