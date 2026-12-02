class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        # Does a word end here, which one?
        self.idx = -1
        # How many nodes will still pass through
        self.refs = 0


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for index, word in enumerate(words):
            cur = root
            root.refs += 1
            for ch in word:
                order = ord(ch) - ord("a")
                if cur.children[order] is None:
                    cur.children[order] = TrieNode()
                cur = cur.children[order]
                cur.refs += 1
            # Each end has the index of the word ending there
            cur.idx = index
        
        rows, cols = len(board), len(board[0])
        res= []
        def dfs(r,c,node):
            # Either out of board or cell already used in this path
            if r < 0 or r>= rows or c < 0 or c >= cols or board[r][c] == "*":
                return 0
            ch = board[r][c]
            # If the cell is some words next character, we explore
            order = ord(ch) - ord("a")
            child = node.children[order]
            # This letter is not some words next letter
            if child is None:
                return 0
            
            board[r][c] = "*"
            found = 0

            if child.idx != -1:
                res.append(words[child.idx])
                child.idx = -1
                found = 1
            
            found += dfs(r + 1, c, child)
            found += dfs(r - 1, c, child)
            found += dfs(r, c + 1, child)
            found += dfs(r, c - 1, child)

            # There is no more words that will pass through this node
            child.refs -= found
            if child.refs == 0:
                node.children[order] = None
            
            # Restore the board
            board[r][c] = ch
            return found

        for r in range(rows):
            for c in range (cols):
                root.refs -= dfs(r,c,root)
        return res


            





        