class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        dictionary={}
        for idx,char in enumerate(order):
            dictionary[char]=idx
        
        for one,two in zip(words,words[1:]):
            minlen=min(len(one),len(two))
            if one[:minlen]==two[:minlen] and len(one)>len(two):
                return False
            for n in range(minlen):
                if dictionary[one[n]]<dictionary[two[n]]:
                    break
                if dictionary[one[n]]>dictionary[two[n]]:
                    return False
        return True