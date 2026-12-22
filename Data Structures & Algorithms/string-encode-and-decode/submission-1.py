class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = []
        for s in strs:
            if not s:
                encoded_string.append("")
            n = len(s)
            encoded_string.append("#")
            encoded_string.append(str(n))
            encoded_string.append("#")
            encoded_string.append(s)

        return "".join(encoded_string)

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0
        while index < len(s):
            end = index + 1
            while s[end] != "#":
                end += 1
            length = int(s[index + 1:end])
            end += 1
            result.append("".join(s[end:end + length]))
            index = end + length

        return result

