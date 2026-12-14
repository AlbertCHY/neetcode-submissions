class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allowedset = set()
        for c in allowed:
            allowedset.add(c)

        res = 0
        for word in words:
            flag = True
            for c in word:
                if c not in allowedset:
                    flag = False
            if flag:
                res += 1

        return res