class Solution:
    def countBits(self, n: int) -> List[int]:
        answer = [0]
        for num in range(1, n+1):
            count = 0
            while num>0:
                count += num & 0x1
                num>>=1
            answer.append(count)
        return answer