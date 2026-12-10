# Last updated: 12/10/2026, 1:11:56 AM
# 2D Matrix + Two pointers
1class Solution:
2    def candyCrush(self, board: list[list[int]]) -> list[list[int]]:
3        R, C = len(board), len(board[0])
4        
5        while True:
6            crushed = False
7            
8            # 1. 横向扫描标记（每次看连续 3 个）
9            for r in range(R):
10                for c in range(C - 2):
11                    val = abs(board[r][c])
12                    if val != 0 and val == abs(board[r][c + 1]) == abs(board[r][c + 2]):
13                        board[r][c] = board[r][c + 1] = board[r][c + 2] = -val
14                        crushed = True
15                        
16            # 2. 纵向扫描标记（每次看连续 3 个）
17            for r in range(R - 2):
18                for c in range(C):
19                    val = abs(board[r][c])
20                    if val != 0 and val == abs(board[r + 1][c]) == abs(board[r + 2][c]):
21                        board[r][c] = board[r + 1][c] = board[r + 2][c] = -val
22                        crushed = True
23            
24            # 如果本轮没有任何糖果被标记，说明棋盘已稳定，退出循环
25            if not crushed:
26                break
27                
28            # 3. 重力下落（按列处理，双指针原地压缩）
29            for c in range(C):
30                write_r = R - 1
31                for r in range(R - 1, -1, -1):
32                    if board[r][c] > 0:
33                        board[write_r][c] = board[r][c]
34                        write_r -= 1
35                # 顶部剩余位置补 0
36                for r in range(write_r, -1, -1):
37                    board[r][c] = 0
38                    
39        return board