class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        s = ""


        if not digits:
            return []

        store = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }


        def backtrack(idx):

            nonlocal s

            if idx >= len(digits):
                res.append(s)
                return
            
            digit = int(digits[idx])

            for char in store[digit]:
                s = s + char
                backtrack(idx+1)
                s = s[:len(s) - 1]


        backtrack(0)


        return res