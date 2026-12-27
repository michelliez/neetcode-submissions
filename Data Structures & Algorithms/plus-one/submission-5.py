class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        def digit_is_nine(i):
            if i<0:
                digits.insert(0,1)
                return
            if digits[i] == 9:
                digits[i] = 0
                return digit_is_nine(i-1)
            else:
                digits[i] = digits[i] + 1

        digit_is_nine(len(digits)-1)
        return digits
