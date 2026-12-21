class Solution:
    def decodeString(self, s: str) -> str:
        numst=[]
        strst=[]
        num=0
        string=[]
        for i in range(len(s)):
            c=s[i]
            if c.isdigit():
                num=num*10+int(c)
            elif c=='[':
                numst.append(num)
                strst.append(string)
                num=0
                string=[]
            elif c==']':
                cnt=numst.pop()
                parent=strst.pop()
                for i in range(cnt):
                    parent.extend(string)
                string=parent
            else:
                string.append(c)
        return "".join(string)




            

        