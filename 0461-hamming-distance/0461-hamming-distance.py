class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        count = 0
        a = bin(x)[2:]
        b = bin(y)[2:]

        a = a.zfill(max(len(a), len(b)))
        b = b.zfill(max(len(a), len(b)))

        for i in range(len(a)):
            if a[i] != b[i]:
                count += 1

        return count
