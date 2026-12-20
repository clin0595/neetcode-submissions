class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        equationList = []
        equation = []
        for elem in tokens:
            
            if elem == "+" or elem == "-" or elem == "*" or elem == "/" :
                r = int(equation.pop())
                l = int(equation.pop())
                if elem == "+" :
                    equation.append(l + r)
                elif elem == "-":
                    equation.append(l - r)
                elif elem == "*":
                    equation.append(l * r)
                elif elem == "/":
                    equation.append(l / r)
            else :
                equation.append(elem)
        return int(equation[0])