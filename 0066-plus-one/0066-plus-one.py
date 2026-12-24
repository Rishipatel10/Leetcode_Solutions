class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        s = ""
        for i in range(len(digits)):
            s += str(digits[i])
        ans = int(s) + 1
        str1 = str(ans)
        list1 = []
        for i in range(len(str1)):
            list1.append(int(str1[i]))
        return list1