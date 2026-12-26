class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(st)}#{st}" for st in strs)

    def decode(self, s: str) -> List[str]:
        i = 0
        decoded = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            s_len = int(s[i:j])
            fromm = j + 1
            to = fromm + s_len
            decoded.append(s[fromm:to])
            i = to
        
        return decoded
