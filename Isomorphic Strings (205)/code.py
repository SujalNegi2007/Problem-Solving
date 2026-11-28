class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Method - 1
        # seen = {}
        # for i in range(len(s)):
        #     if s[i] not in seen:
        #         if t[i] in seen.values():
        #             return False
        #         seen[s[i]] = t[i]
        #     else:
        #         if seen[s[i]] != t[i]:
        #             return False
        # return True
        # _____________________________________
        # Method - 2
        seen = {}
        t_seen = set()
        for i in range(len(s)):
            if s[i] not in seen:
                if t[i] in t_seen:
                    return False
                seen[s[i]] = t[i]
                t_seen.add(t[i])
            elif seen[s[i]] != t[i]:
                return False
        return True
