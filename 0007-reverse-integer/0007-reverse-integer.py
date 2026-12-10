
class Solution:
    def reverse(self, x: int) -> int:

        rev = 0

        while x != 0:

            digit = abs(x) % 10
            if x < 0:
                digit = -digit

            x = int(x / 10)

            if rev > 214748364 or (rev == 214748364 and digit > 7):
                return 0

            if rev < -214748364 or (rev == -214748364 and digit < -8):
                return 0

            rev = rev * 10 + digit

        return rev

