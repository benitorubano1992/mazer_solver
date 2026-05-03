from cell import Cell
from window import Window
import random
import time
class Maze():
    def __init__(
        self,
        x1,
        y1,
        num_rows,
        num_cols,
        cell_size_x,
        cell_size_y,
        win:Window=None,
        seed:int = None
    ):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells =[]
        if seed:
            random.seed(seed)
        
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0,0)
        self.__reset_cells_visited()
    def __create_cells(self):
        
        for i in range(0,self.__num_rows):
            row_cells=[]
            for j in range(0,self.__num_cols):
                row_cells.append(Cell(self.__win))
            self.__cells.append(row_cells)
        if self.__win is None:
            return 
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                self.__draw_cell(i,j)

    def __draw_cell(self, i, j):
        if self.__win is None:
            return
        cell_actual:Cell = self.__cells[i][j]
        x1 = self.__x1 + i * self.__cell_size_x
        y1 = self.__y1 + j * self.__cell_size_y
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        cell_actual.draw(x1,y1,x2,y2)
        self.__animate()
    def __animate(self):
       if self.__win is None:
           return
       self.__win.redraw()
       time.sleep(0.05)
    def __break_entrance_and_exit(self):
        start_cell:Cell= self.__cells[0][0]
        start_cell.has_top_wall = False
        self.__draw_cell(0,0)
        end_cell:Cell = self.__cells[self.__num_rows -1][self.__num_cols - 1]
        end_cell.has_bottom_wall = False
        self.__draw_cell(self.__num_rows -1,self.__num_cols - 1)
    
    def __get_next_visited_cells(self,i,j):
        next_index=[]
        if i > 0:
            cell:Cell = self.__cells[i-1][j]
            if not cell.visited:
                next_index.append((i -1,j))
        if i < self.__num_rows-1 and not self.__cells[i+1][j].visited:
            next_index.append((i+1,j))
        if j > 0 and not self.__cells[i][j -1].visited:
            next_index.append((i,j -1))
        if j < self.__num_cols -1 and not self.__cells[i][j +1].visited: 
            next_index.append((i,j+1))
        return next_index


    def __break_walls_r(self, i, j):
        
        current_row = i
        current_column = j
        current:Cell=self.__cells[i][j]
        current.visited=True
        while True:
            next_visited_cells=self.__get_next_visited_cells(i,j)
            if len(next_visited_cells) == 0:
                self.__draw_cell(current_row,current_column)
                return
            next_direction = random.randrange(len(next_visited_cells))
            next_row,next_column = next_visited_cells[next_direction]
            if next_row == current_row +1:
                self.__cells[current_row][current_column].has_right_wall=False
                self.__cells[next_row][current_column].has_left_wall =False
            if next_row == current_row -1:
                self.__cells[current_row][current_column].has_left_wall = False
                self.__cells[next_row][current_column].has_right_wall= False
            if next_column == current_column +1:
                self.__cells[current_row][current_column].has_bottom_wall=False
                self.__cells[current_row][next_column].has_top_wall = False
            if next_column == current_column - 1:
                 self.__cells[current_row][current_column].has_top_wall=False
                 self.__cells[current_row][next_column].has_bottom_wall=False

            self.__break_walls_r(next_row,next_column)       
                
    def __reset_cells_visited(self):
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                self.__cells[i][j].visited = False
    def _solve_r(self,i,j):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_rows -1 and j == self.__num_cols -1:
            return True
        next_directions=self.__get_next_visited_cells(i,j)
        for directions in next_directions:
            next_cell_row,next_cell_column = directions
            if next_cell_row == i+1 and self.__cells[i][j].has_right_wall:
                continue
            if next_cell_row == i -1 and self.__cells[i][j].has_left_wall:
                continue
            if next_cell_column == j+1 and self.__cells[i][j].has_bottom_wall:
                continue
            if next_cell_column == j -1 and self.__cells[i][j].has_top_wall:
                continue
            self.__cells[i][j].draw_move(self.__cells[next_cell_row][next_cell_column])
            result = self._solve_r(next_cell_row,next_cell_column)
            if result:
                return result
            self.__cells[i][j].draw_move(self.__cells[next_cell_row][next_cell_column],result)
        return False
    def solve(self):
        return self._solve_r(0,0)

        


            







