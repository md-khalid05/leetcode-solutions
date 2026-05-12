class Solution(object):
    def digitCount(self, num):
        """
        :type num: str
        :rtype: bool
        """
        d={}
        for i in num:
            if i in d.keys():
                d[i] += 1
            else:
                d[i] = 1
        for i in range(len(num)):
            if d.get(str(i),0) == int(num[i]):
                continue
            else:
                return False
        return True
