class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0 

        for i in tokens:
            if (i == "+"):
                operand1 = int(stack.pop())
                operand2 = stack.pop()
                addres = operand1 + operand2
                stack.append(addres)
                res += addres
            elif(i =="-"):
                operand1 = stack.pop()
                operand2 = stack.pop()
                subres = operand2 - operand1
                stack.append(subres)
            elif(i == "*"):
                operand1 = stack.pop()
                operand2 = stack.pop()
                mulres = operand1 * operand2
                stack.append(mulres)
                res += int(mulres)
            elif(i =="/"):
                operand1 = stack.pop()
                operand2 = stack.pop()
                divres = int(operand2 / operand1)
                stack.append(divres)
                res += int(divres)
                

            else:
                stack.append(int(i))

        return stack[0]
                
            
