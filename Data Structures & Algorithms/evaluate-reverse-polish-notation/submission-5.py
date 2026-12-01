class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i in "+-*/":
                a = stack.pop()
                b = stack.pop()
                match i:
                    case "+":
                        res = a + b
                        stack.append(res)
                    case "-":
                        res = b - a
                        stack.append(res)
                    case "*":
                        res = a * b
                        stack.append(res)
                    case "/":
                        res = int(b/a)
                        stack.append(res)
            else:
                stack.append(int(i))
        return stack[0]