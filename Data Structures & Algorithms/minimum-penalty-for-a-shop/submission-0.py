class Solution:
    def bestClosingTime(self, customers: str) -> int:
        minPenalty = 0
        currPenalty = 0
        res = 0

        for i, c in enumerate(customers):
            if c == "Y":
                currPenalty += 1
            else:
                currPenalty -= 1

            if currPenalty > minPenalty:
                minPenalty = currPenalty
                res = i + 1

        return res