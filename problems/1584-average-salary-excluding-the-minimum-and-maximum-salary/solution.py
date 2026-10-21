class Solution:
    def average(self, salary: list[int]) -> float:
        n = len(salary)
        Max = max(salary)
        Min = min(salary)

        count = 0
        add = 0
        for i in range(n):
            if salary[i] == Max or salary[i] == Min:
                continue
            else:
                count += 1
                add += salary[i] 

        return add/count       
