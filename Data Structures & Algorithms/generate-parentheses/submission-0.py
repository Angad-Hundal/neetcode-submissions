class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        sol = []

        def dfs(openN, closeN):

            if openN == closeN == n:
                res.append("".join(sol))
                return

            # Add (
            if openN < n:
                sol.append("(")
                dfs(openN + 1, closeN)
                sol.pop()

            # Add )
            if closeN < openN:
                sol.append(")")
                dfs(openN, closeN + 1)
                sol.pop()

        dfs(0, 0)
        return res