class TrieNode:

    def __init__(self):
        self.children = {}
        self.end = False

    def add_word(self, word: str):
        curr = self
        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]
        curr.end = True


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:

        # add all words to Trie
        root = TrieNode()
        for w in words:
            curr = root
            for c in w:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]
            curr.end = True
            


        ROWS, COLS = len(board), len(board[0])
        visit = set()
        res = set()

        def dfs(r, c, node, word:str):

            if (r < 0 or c < 0 or 
                r == ROWS or c == COLS or 
                board[r][c] not in node.children or 
                (r,c) in visit):
                return

            visit.add((r, c))

            node = node.children[board[r][c]]
            word += board[r][c]

            if node.end:
                res.add(word)

            dfs(r + 1, c, node, word)
            dfs(r, c + 1, node, word)
            dfs(r - 1, c, node, word)
            dfs(r, c - 1, node, word)
        
            visit.remove((r, c))
        
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")
            
        return list(res)

        


        