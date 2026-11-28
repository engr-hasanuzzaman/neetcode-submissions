class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ans = 0
        stack = []

        for token in tokens:
            if token in ['+', '-', '*', '/']:
                # print(token, stack)
                n2 = stack.pop()
                n1 = stack.pop()
                res = self.performOperation(n1, n2, token)
                stack.append(res)
            else:
                num = int(token)
                stack.append(num)
                
        return stack[0]
    
    def performOperation(self, n1, n2, op):
        if op == '+':
            return n1 + n2
        elif op == '-':
            return n1 - n2
        elif op == '/':
            return int(n1 / n2)
        else:
            return n1 * n2

    def isInt(self, token):
        try:
            num = int(token)
            return num
        except ValueError:
            return None
