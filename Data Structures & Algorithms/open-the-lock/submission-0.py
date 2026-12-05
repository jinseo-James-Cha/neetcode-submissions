from collections import deque

class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        """
        4 circular wheels
        10 slots 0 ~ 9

        '0000'
        no deadends
        """
        dead = set(deadends)

        if "0000" in dead:
            return -1

        queue = deque([("0000", 0)])
        visited = {"0000"}

        while queue:
            current, moves = queue.popleft()

            if current == target:
                return moves

            for i in range(4):
                digit = int(current[i])

                for change in [1, -1]:
                    new_digit = (digit + change) % 10

                    next_state = (
                        current[:i]
                        + str(new_digit)
                        + current[i+1:]
                    )

                    if next_state in dead or next_state in visited:
                        continue

                    visited.add(next_state)
                    queue.append((next_state, moves + 1))

        return -1