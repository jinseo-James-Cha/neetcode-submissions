class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        """
        n = 1 - n

        town judge
        - trust nobody
        - everybody except itself trusts town judge
        - one person


        trust[i] = ai, bi 
        ai trust bi

        if no town judge, return -1
        """
        give_trust = [0] * (n+1)
        receive_trust = [0] * (n+1)
        for a, b in trust:
            give_trust[a] += 1
            receive_trust[b] += 1
        
        for i in range(1, n + 1):
            if receive_trust[i] == n - 1 and give_trust[i] == 0:
                return i
        return -1