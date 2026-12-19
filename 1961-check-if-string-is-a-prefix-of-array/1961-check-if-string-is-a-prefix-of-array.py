class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        for i in words:
            word = i
            for j in range(len(word)):
                if idx == len(s):
                    return False
                if word[j] == s[idx]:
                    idx += 1
                else:
                    return False
            if idx == len(s):
                return True
        return False