class MathOperations:

    def hcf(self, *nums):
        if len(nums) == 2:
            a, b = nums
            while b != 0:
                a, b = b, a % b
            return a

        elif len(nums) == 3:
            a, b, c = nums

            while b != 0:
                a, b = b, a % b
            hcf_ab = a

            while c != 0:
                hcf_ab, c = c, hcf_ab % c
            return hcf_ab

    def lcm(self, *nums):
        if len(nums) == 2:
            a, b = nums

            x, y = a, b
            while y != 0:
                x, y = y, x % y
            hcf = x

            return (a * b) // hcf

        elif len(nums) == 3:
            a, b, c = nums

            x, y = a, b
            while y != 0:
                x, y = y, x % y
            hcf = x

            lcm_ab = (a * b) // hcf

            x, y = lcm_ab, c
            while y != 0:
                x, y = y, x % y
            hcf = x

            return (lcm_ab * c) // hcf


obj = MathOperations()

print("HCF of 12 and 18 =", obj.hcf(12, 18))
print("HCF of 12, 18 and 24 =", obj.hcf(12, 18, 24))

print("LCM of 12 and 18 =", obj.lcm(12, 18))
print("LCM of 12, 18 and 24 =", obj.lcm(12, 18, 24))