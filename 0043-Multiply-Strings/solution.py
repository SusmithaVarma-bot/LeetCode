class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m = len(num1)
        n = len(num2)
        result = [0] * (m + n)
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                a = int(num1[i])
                b = int(num2[j])

                product = a * b

                position = i + j + 1

                total = product + result[position]

                result[position] = total % 10
                result[position - 1] += total // 10

        answer = ''.join(str(x) for x in result)

        return answer.lstrip('0')
                


        