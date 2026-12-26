class Solution:
    def reorganizeString(self, s: str) -> str:
        n = len(s)
        counts = {}
        max_ch = ""
        max_cnt = 0
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1
            if counts[ch] > max_cnt:
                max_cnt = counts[ch]
                max_ch = ch
        if max_cnt > (n + 1) // 2:
            return ""
        res = [""] * n
        idx = 0
        for _ in range(max_cnt):
            res[idx] = max_ch
            idx += 2
        del counts[max_ch]
        for ch, cnt in counts.items():
            for _ in range(cnt):
                if idx >= n:
                    idx = 1
                res[idx] = ch
                idx += 2
        return "".join(res)