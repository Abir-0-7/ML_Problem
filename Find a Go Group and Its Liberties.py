import numpy as np

def go_group_liberties(board: list, row: int, col: int) -> tuple:
    """
    Returns: a tuple of two sorted coordinate lists: group and liberties.
    """
    n=len(board)
    m=len(board[0])
    v=board[row][col]
    if v==0:
        return ([], [])
    visited= set()
    vp=set()
    def dfs(r, c):
        if (r, c) in visited:
            return
        visited.add((r, c))
        for dr,dc in [(0, 1),(0, -1),(1, 0),(-1, 0)]:
            nr,nc=r+dr,c+dc
            if 0<=nr<n and 0<=nc<m:

                if board[nr][nc]==v:
                    dfs(nr, nc)

                elif board[nr][nc]==0:
                    vp.add((nr, nc))

    dfs(row,col)

    x=sorted(visited)
    y=sorted(vp)

    return (x,y)