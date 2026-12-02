import re
class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        s = re.findall(r'[a-z]+', paragraph.lower())
        freq = {}

        for i in range(len(s)):
            word = s[i].strip("!?',;.")
            if word not in banned:
                if word in freq:
                    freq[word] += 1
                else:
                    freq[word] = 1
        ans =""
        maxi = 0
        for i in freq:
            if freq[i] > maxi:
                maxi = freq[i]
                ans = i
        return ans