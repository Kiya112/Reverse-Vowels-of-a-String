class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"       
        found = ""
        for c in s:
            if c in vowels:
                found = found + c
        result = ""
        index = len(found) - 1
        for c in s:
            if c in vowels:
                result = result + found[index]
                index = index - 1
            else:
                result = result + c
        return result                