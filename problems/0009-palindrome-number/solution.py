class Solution:
    def isPalindrome(self, x: int) -> bool:

        temp = x
        reverseValue = 0
        while temp > 0:
            rem = temp % 10
            reverseValue = reverseValue * 10 + rem
            temp = temp // 10
        
        if x == reverseValue:
            return True
        else:
            print(reverseValue)
            return False

        
