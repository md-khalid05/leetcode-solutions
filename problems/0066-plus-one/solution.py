class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        n = len(digits)
        j = n - 1

        while j >= 0:
            if digits[j] < 9:
                digits[j] += 1
                return digits
            else:
                digits[j] = 0
                j -= 1
        return [1] + digits

        
