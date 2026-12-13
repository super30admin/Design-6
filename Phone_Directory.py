# Time Complexity : O(1)
# Space Complexity : O(N)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this :

# Your code here along with comments explaining your approach
# Use a HashSet to maintain all unassigned phone numbers.
# Initially, add all numbers from 0 to maxNumbers-1 to the set.
# For get(), if the set is not empty, use pop() to remove and return an available number. Otherwise, return -1.
# For check(), return True if the number exists in the set, otherwise return False.
# For release(), add the number back to the set if it is not already present.
# We dont need to maintain another data structure in Python since average time is O(1)
# But in Java we have to use either LinkedHashSet or 2 data structures Queue and HashSet

class PhoneDirectory:

    def __init__(self, maxNumbers: int):
        self.numset = set() # Non assigned numbers
        self.queue = deque()
        for i in range(0,maxNumbers):
            self.queue.append(i)
            self.numset.add(i)

    def get(self) -> int:
        if self.queue:
            num = self.queue.popleft()
            self.numset.remove(num)
            return num
        return -1

    def check(self, number: int) -> bool:
        if number in self.numset:
            return True
        return False

    def release(self, number: int) -> None:
        if number not in self.numset:
            self.numset.add(number)
            self.queue.append(number)