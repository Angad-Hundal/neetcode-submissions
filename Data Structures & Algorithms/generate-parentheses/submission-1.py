class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []

        def validate(s):
            stack = []

            for char in s:
                if char == "(":
                    # opening (
                    stack.append("(")
                else:
                    # closing )
                    # pop the element and check if that is (
                    if not stack:
                        return False
                    pop = stack.pop()
                    if pop == "(":
                        continue
                    else:
                        return False

            return len(stack) == 0


        def dfs(s):
            if 2*n == len(s):
                if validate(s):
                    res.append(s)
                return
            
            # try with both
            dfs(s + '(')
            dfs(s + ')')

        dfs("")
        return res
        