class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        table = defaultdict(int)

        for word in s1.split():
            table[word] += 1
        for word in s2.split():
            table[word] += 1

        res = []
        for key in table.keys():
            if table[key] == 1:
                res.append(key)

        return res
