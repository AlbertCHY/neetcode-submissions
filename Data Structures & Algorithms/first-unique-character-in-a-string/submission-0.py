class Solution:
    def firstUniqChar(self, s: str) -> int:
        checker = defaultdict(int)

        for c in s:
            checker[c] += 1

        for i, c in enumerate(s):
            if checker[c] == 1:
                return i

        return -1