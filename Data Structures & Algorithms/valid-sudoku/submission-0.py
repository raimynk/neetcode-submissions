class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen=set()

        for row in range(9):
            for col in range(9):

                value=board[row][col]

                if value==".":
                    
                    continue
                if value not in "123456789":
                    return False
                
                checks=(
                    ("row",row,value),
                    ("col",col,value),
                    ("box",row//3,col//3,value),
                )

                for check in checks:
                    if check in seen:
                        return False
                    seen.add(check)
        return True
