class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        d={}
        for i in sentence:
            if i in d.keys():
                d[i]+=1
            else:
                d[i]=1

        if len(d.keys()) == 26:
            return True
        else:
            return False   
