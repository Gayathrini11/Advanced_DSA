""" 
   1315
        """
class Solution:
    def countNegativeNumbers(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        col = len(grid[0])
        count = 0
        for r in range(rows):
            for c in range(col):
                if grid[r][c] < 0:
                    count += 1
        return count

'''
   832
   '''


class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        for row in image:
            left = 0
            right = len(row) - 1
            while left <= right:
                row[left], row[right] = 1 - row[right], 1- row[left]
                    
                left += 1
                right -= 1
        return image