class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        def exists(board, i, j, word, ind):
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]):
                return False
            if board[i][j] == '*' or board[i][j] != word[ind]:
                return False
            if ind == len(word) - 1:
                return True
            ch = board[i][j]
            board[i][j] = '*'
            res = (exists(board, i+1, j, word, ind + 1) or 
            exists(board, i-1, j, word, ind + 1) or 
            exists(board, i, j + 1, word, ind + 1) or  
            exists(board, i, j - 1, word, ind + 1))
            board[i][j] = ch
            return res



        # word_arr = list(word)
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == word[0] and exists(board, i, j, word, 0):
                    return True
        return False

        