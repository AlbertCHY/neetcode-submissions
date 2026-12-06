class Solution:
    def isCircularSentence(self, sentence: str) -> bool:

        if sentence[0] != sentence[-1]:
            return False

        last = None
        for i in range(len(sentence) - 1, -1, -1):
            if sentence[i] == " ":
                last = sentence[i + 1]
            elif last:
                if last != sentence[i]:
                    return False
                last = None

        return True
