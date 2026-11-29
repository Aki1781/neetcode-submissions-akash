class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        
        queue = deque()
        directions = [
            [0, 1],
            [0, -1],
            [1, 0],
            [-1, 0],
            [1, 1],
            [-1, 1],
            [1, -1],
            [-1, -1]
        ]
        visit = set()

        ROWS, COLS = len(grid), len(grid[0])
        queue.append((0, 0, 1))

        if grid[0][0] == 1 or grid[ROWS - 1][COLS - 1] == 1:
            return -1
        
        while queue:
            r, c, length = queue.popleft()
            
            if r == ROWS - 1 and c == COLS - 1:
                return length
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not(nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] == 1 or (nr, nc) in visit):
                    queue.append((nr, nc, length + 1))
                    visit.add((nr, nc))
        
        return -1
