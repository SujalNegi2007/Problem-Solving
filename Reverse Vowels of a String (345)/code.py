class Solution:
    def reverseVowels(self, s: str) -> str:
        # Try - 1 (Failed)
        """start = 0
        end = len(s)-1
        list_s = list(s)
        vowels = {'a', 'e', 'i', 'o', 'u'}
        while start < end:
            if list_s[start] in vowels:
                if list_s[end] in vowels:
                    list_s[start], list_s[end] = list_s[end], list_s[start]
                    start += 1
                end -= 1
            else:
                start += 1
            if list_s[end] not in vowels:
                end -= 1
        return "".join(list_s)"""
        # Try - 2 (Passed)
        """start = 0
        end = len(s)-1
        list_s = list(s)
        vowels = {'a', 'e', 'i', 'o', 'u'}
        while start < end:
            if list_s[start].lower() in vowels:
                if list_s[end].lower() in vowels:
                    list_s[start], list_s[end] = list_s[end], list_s[start]
                    start += 1
                end -= 1
            else:
                start += 1
            if list_s[end].lower() not in vowels:
                end -= 1
        return "".join(list_s)"""
        # Try - 3
        start = 0
        end = len(s)-1
        list_s = list(s)
        vowels = {'a', 'e', 'i', 'o', 'u'}
        while start < end:
            if list_s[start].lower() in vowels:
                while list_s[end].lower() not in vowels:
                    end -= 1
                list_s[start], list_s[end] = list_s[end], list_s[start]
                start += 1
                end -= 1
            else:
                start += 1
        return "".join(list_s)
