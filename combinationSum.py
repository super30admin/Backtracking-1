class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        current = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(current.copy())
                return

            if remaining < 0:
                return

            for i in range(start, len(candidates)):
                current.append(candidates[i])

                # We can use the same number again
                backtrack(i, remaining - candidates[i])

                current.pop()

        backtrack(0, target)
        return result

# Time Complexity: O(N^(T/M)) approximately, where T is target and M is the smallest candidate
# Space Complexity: O(T/M) for the recursion stack, excluding the output