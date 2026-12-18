class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1 = [int(s) for s in version1.split('.')]
        v2 = [int(s) for s in version2.split('.')]
        n1, n2 = len(v1), len(v2)

        for i in range(min(n1, n2)):
            if v1[i] > v2[i]:
                return 1
            elif v1[i] < v2[i]:
                return -1
        for i in range(min(n1, n2), max(n1, n2)):
            if i < n1:
                if v1[i] > 0:
                    return 1
            else:
                if v2[i] > 0:
                    return -1
        return 0
        