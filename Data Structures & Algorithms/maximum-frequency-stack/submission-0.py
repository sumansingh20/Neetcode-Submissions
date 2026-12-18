class FreqStack:
    def __init__(self):
        self.freq = {}
        self.groups = {}
        self.max_freq = 0

    def push(self, val: int) -> None:
        f = self.freq.get(val, 0) + 1
        self.freq[val] = f
        if f > self.max_freq:
            self.max_freq = f
        if f not in self.groups:
            self.groups[f] = []
        self.groups[f].append(val)

    def pop(self) -> int:
        bucket = self.groups[self.max_freq]
        val = bucket.pop()
        self.freq[val] -= 1
        if not bucket:
            self.max_freq -= 1
        return val