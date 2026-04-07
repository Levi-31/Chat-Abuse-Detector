class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word.lower():   # ✅ normalize here
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def mask_text(self, text):
        text_list = list(text)
        lower_text = text.lower()   # ✅ normalize once
        n = len(text)

        for i in range(n):
            node = self.root
            j = i

            while j < n and lower_text[j] in node.children:
                node = node.children[lower_text[j]]

                if node.is_end:
                    # keep first letter, mask rest
                    for k in range(i + 1, j + 1):
                        text_list[k] = '*'

                j += 1

        return "".join(text_list)