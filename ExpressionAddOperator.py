class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        result = []

        def backtrack(index, path, value, last):
            if index == len(num):
                if value == target:
                    result.append(path)
                return

            for i in range(index, len(num)):
                # Skip numbers with leading zeros
                if i > index and num[index] == "0":
                    break

                current = num[index:i + 1]
                number = int(current)

                if index == 0:
                    backtrack(i + 1, current, number, number)
                else:
                    # Try addition
                    backtrack(
                        i + 1,
                        path + "+" + current,
                        value + number,
                        number
                    )

                    # Try subtraction
                    backtrack(
                        i + 1,
                        path + "-" + current,
                        value - number,
                        -number
                    )

                    # Try multiplication
                    backtrack(
                        i + 1,
                        path + "*" + current,
                        value - last + last * number,
                        last * number
                    )

        backtrack(0, "", 0, 0)
        return result

# Time Complexity: O(4^N * N), where N is the length of the input string
# Space Complexity: O(N^2) for recursion and expression building, excluding the output