class PhoneDirectory:

    def __init__(self, maxNumbers: int):
        # Initially, every number is available
        self.available = set(range(maxNumbers))

    def get(self) -> int:
        # If no numbers are available, return -1
        if not self.available:
            return -1

        # Pick one available number and remove it
        number = self.available.pop()
        return number

    def check(self, number: int) -> bool:
        # Check if this number is still available
        return number in self.available

    def release(self, number: int) -> None:
        # Add the number back so it can be used again
        self.available.add(number)

# Time Complexity:
# get(): O(1) average - Set pop removes an available number.
# check(): O(1) average - Set lookup.
# release(): O(1) average - Set insertion.

# Space Complexity: O(n) - The set stores up to maxNumbers values.