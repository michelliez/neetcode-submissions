class Solution:
    def isHappy(self, n: int) -> bool:
        cycle_member = set()
        while n not in cycle_member:
            digits_squared = 0
            cycle_member.add(n)

            while n:
                tens = n%10
                n=(n-tens)//10
                digits_squared += tens**2
            n = digits_squared
            if digits_squared == 1:
                return True
        return False

