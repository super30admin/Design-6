from collections import deque

class PhoneDirectory:

    # Method 1 - Queue of available numbers + set of taken numbers - USE IF released numbers should be reused in the order they were freed (FIFO)
    # (for "always give the smallest free number", use a min-heap instead of the queue)
    # The queue hands out the next free number in O(1); the set answers "is this taken?" in O(1).
    # Guard in release: only release a number that's actually taken. Otherwise a double release
    # would put the same number in the queue twice, and two people could get it.
    # TC - __init__ O(n); get, check, release O(1)
    # SC - O(n): every number is in either the queue or the set
    # def __init__(self, maxNumbers: int):
    #     self.q = deque(range(maxNumbers))   # all numbers start out available
    #     self.taken = set()                  # numbers currently assigned
    #
    # def get(self) -> int:
    #     if not self.q:
    #         return -1                       # nothing available
    #     num = self.q.popleft()
    #     self.taken.add(num)
    #     return num
    #
    # def check(self, number: int) -> bool:
    #     return number not in self.taken     # available = not taken
    #
    # def release(self, number: int) -> None:
    #     if number in self.taken:            # ignore numbers that are already free
    #         self.taken.remove(number)
    #         self.q.append(number)

    # Method 2 - A single set of available numbers - USE IF the order of reusing freed-up numbers doesn't matter
    # get can return ANY free number, so set.pop() (removes some number in O(1)) is enough: no queue needed.
    # Adding a number that's already in a set does nothing, so a double release can't create duplicates.
    # TC - __init__ O(n); get, check, release O(1) on average
    # SC - O(n)
    def __init__(self, maxNumbers: int):
        self.available = set(range(maxNumbers))

    def get(self) -> int:
        if not self.available:
            return -1
        return self.available.pop()          # removes and returns some free number

    def check(self, number: int) -> bool:
        return number in self.available

    def release(self, number: int) -> None:
        self.available.add(number)           # adding a number that's already there does nothing
