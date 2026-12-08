class TrieNode:
    def __init__(self):
        self.children = {}
        self.sentences = set()


class AutocompleteSystem:

    def __init__(self, sentences: List[str], times: List[int]):
        self.root = TrieNode()
        self.count = {}
        self.current = self.root
        self.prefix = ""

        # Store every sentence and its frequency
        for sentence, time in zip(sentences, times):
            self.count[sentence] = time
            self.add_sentence(sentence)

    def add_sentence(self, sentence):
        node = self.root

        # Add the sentence to every prefix node in the Trie
        for char in sentence:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]
            node.sentences.add(sentence)

    def input(self, c: str) -> List[str]:

        # '#' means the user has finished typing the sentence
        if c == '#':
            self.count[self.prefix] = self.count.get(self.prefix, 0) + 1
            self.add_sentence(self.prefix)

            # Reset everything for the next search
            self.prefix = ""
            self.current = self.root
            return []

        self.prefix += c

        # Move to the next Trie node
        if self.current:
            self.current = self.current.children.get(c)

        # No matching prefix exists
        if not self.current:
            return []

        # Sort by frequency (high to low), then alphabetically
        return sorted(
            self.current.sentences,
            key=lambda s: (-self.count[s], s)
        )[:3]


# Time Complexity:
# Initialization: O(total characters in all sentences).
# Insert sentence: O(L), where L is the sentence length.
# Each input character: O(K log K), where K is the
# number of sentences matching the current prefix (for sorting).

# Space Complexity: O(total prefix-sentence entries stored in the Trie).

# This problem is similar to the autocomplete feature in Google search.

# We are given:
# - A list of previously typed sentences.
# - How many times each sentence was typed.
# As the user types characters, return the top 3 matching sentences.

# Rules:
# 1. Higher frequency comes first.
# 2. If frequencies are equal, sort alphabetically.
# 3. When the user types #, the sentence is completed and its frequency increases by 1.