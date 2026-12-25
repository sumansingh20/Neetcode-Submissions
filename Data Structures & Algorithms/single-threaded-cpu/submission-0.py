import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        arr = []
        for i, (enq, proc) in enumerate(tasks):
            arr.append((enq, proc, i))
        arr.sort()
        heap = []
        ans = []
        n = len(arr)
        i = 0
        time = 0
        while i < n or heap:
            if not heap and time < arr[i][0]:
                time = arr[i][0]
            while i < n and arr[i][0] <= time:
                heapq.heappush(heap, (arr[i][1], arr[i][2]))
                i += 1
            proc, idx = heapq.heappop(heap)
            time += proc
            ans.append(idx)
        return ans