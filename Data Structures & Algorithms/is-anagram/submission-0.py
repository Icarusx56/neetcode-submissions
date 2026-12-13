class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts1 = dict()
        counts2 = dict()
        for letter1 in s:
            if letter1 in counts1:
                counts1[letter1]+=1
            else:
                counts1[letter1]=1
        for letter2 in t:
            if letter2 in counts2:
                counts2[letter2]+=1
            else:
                counts2[letter2]=1
        return counts1 == counts2