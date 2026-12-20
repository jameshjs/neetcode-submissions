class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        #1
        # tmp=[]
        # for i in range(len(s)-1,-1,-1):
        #     tmp.append(s[i])
        # for i in range(len(s)):
        #     s[i]=tmp[i]
        
        #2
        def reverse(l,r):
            if l<r:
                reverse(l+1,r-1)
                s[l],s[r]=s[r],s[l]
        reverse(0,len(s)-1)

        #3
        # stack=[]
        # for i in s:
        #     stack.append(i)
        # for i in range(len(s)):
        #     s[i]=stack.pop()

        #4
        #s.reverse()

        #5
        # l,r=0,len(s)-1
        # while l<r:
        #     s[l],s[r]=s[r],s[l]
        #     l+=1
        #     r-=1