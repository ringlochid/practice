class TrieNode:
    def __init__(self):
        self.child = {}
        self.is_end = False

    def add_word(self, word):
        curr = self.child
        for c in word:
            if c not in curr:
                curr[c] = TrieNode()
            nxt = curr[c]
            curr = nxt.child
        nxt.is_end = True
        
        return
                

class StreamChecker:

    def __init__(self, words: List[str]):
        self.stream = ''
        self.suffix_trie = TrieNode()
        for w in words:
            self.suffix_trie.add_word(w[::-1])
        return

    def query(self, letter: str) -> bool:
        self.stream += letter
        curr = self.suffix_trie
        for i in range(len(self.stream) - 1, -1, -1):
            curr_char = self.stream[i]
            if curr_char not in curr.child:
                return False
            curr = curr.child[curr_char]
            if curr.is_end:
                return True
        return False


# Your StreamChecker object will be instantiated and called as such:
# obj = StreamChecker(words)
# param_1 = obj.query(letter)