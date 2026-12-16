class Solution:
    def decodeString(self, s: str) -> str:
        st = []
        cur_str = ""
        cur_num = 0

        for ch in s:
            if ch.isdigit():
                cur_num = cur_num * 10 + int(ch)
            elif ch == "[":
                st.append((cur_str, cur_num))
                cur_str = ""
                cur_num = 0
            elif ch == "]":
                prev_str, count = st.pop()
                cur_str = prev_str + cur_str * count
            else:
                cur_str += ch

        return cur_str
