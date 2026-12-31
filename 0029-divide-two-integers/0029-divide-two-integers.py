class Solution:
    def divide(self, dividend: int, divisor: int) -> int:

        MAX = 2**31 - 1
        MIN = -2**31

        if dividend == MIN and divisor == -1:
            return MAX

        negative = (dividend < 0) != (divisor < 0)

        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        while dividend >= divisor:

            temp = divisor
            multiple = 1

            while dividend >= temp:
                temp = temp << 1
                multiple = multiple << 1

            temp = temp >> 1
            multiple = multiple >> 1

            dividend -= temp
            quotient += multiple

        if negative:
            quotient = -quotient

        return quotient