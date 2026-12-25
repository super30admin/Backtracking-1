#Problem 1

# We want to build all combinations of numbers that add up to the target.
# Each number can be used multiple times, so at every index we have two choices:
#       Include the current number - stay at the same index (because we can reuse it).
#       Skip the current number - move to the next index.
# We explore all possible choices using backtracking.
# Whenever the target equals zero, we store that combination.
# If the target becomes less than zero or we run out of numbers, we stop exploring that path.


#T: O(2^(m+n)), where m is the candidates length and n is the target
#S: O(n)

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        res = []

        def dfs(i, curr, target):
            if target == 0:
                res.append(curr.copy())
                return

            if i >= len(candidates) or target < 0:
                return

            curr.append(candidates[i])
            dfs(i, curr, target-candidates[i])

            curr.pop()
            dfs(i+1, curr, target)

        dfs(0, [], target)
        return res