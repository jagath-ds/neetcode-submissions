class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack =[]
        a = None
        for i in tokens:
            if(i == "+"):
                a = stack[-1]+stack[-2]
            elif(i=="-"):
                a = stack[-2]-stack[-1]
            elif(i=="*"):
                a = stack[-2]*stack[-1]
            elif(i=="/"):
                a = int(stack[-2]/stack[-1])
            else:
                stack.append(int(i))
                continue
            stack.pop()
            stack.pop()
            stack.append(a)
        return stack[-1]