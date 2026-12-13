# Time Complexity : O(N * L) where N = Number of sentences and L = Maximum length of a sentence
# Space Complexity : O(N * L)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this :

# Your code here along with comments explaining your approach
# Use a HashMap to store sentences along with their frequencies.
# Maintain a prefix string to track the characters entered by the user. For each input character, iterate through the HashMap and find sentences matching the current prefix using startswith().
# Use a minheap of size 3 with a custom comparator to remove sentences with lower frequencies or lexicographically larger sentences when frequencies are equal. 
# Extract the sentences from the heap and reverse the result to obtain the required ordering. When the user enters '#', update the frequency of the completed sentence, reset the prefix, and return an empty list.
 
class Pair:
    def __init__(self, freq, sentence):
        self.freq = freq
        self.sentence = sentence

    def __lt__(self, other):
        if self.freq == other.freq:
            return self.sentence > other.sentence
        return self.freq < other.freq

class AutocompleteSystem:

    def __init__(self, sentences: List[str], times: List[int]):
        self.freqdict = {}
        for i in range(len(sentences)):
            self.freqdict[sentences[i]] = times[i]
        self.prefix = ""

    def input(self, c: str) -> List[str]:
        if c == "#":
            if self.prefix in self.freqdict:
                self.freqdict[self.prefix] += 1
            else:
                self.freqdict[self.prefix] = 1
            self.prefix = ""
            return []
        else:
            self.prefix += c
        minheap = []
        for sentence in self.freqdict:
            if sentence.startswith(self.prefix):
                heapq.heappush(minheap, Pair(self.freqdict[sentence], sentence))
                if len(minheap) > 3:
                    heapq.heappop(minheap)
        result = []
        while minheap:
            node = heapq.heappop(minheap)
            result.append(node.sentence)
        return result[::-1]


