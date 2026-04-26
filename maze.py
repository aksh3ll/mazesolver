from typing import Self
from cell import Cell
from graphics import Window
import time
import random


DIRECTIONS = (
    (-1, 0, 'has_left_wall', 'has_right_wall'),
    (0, -1, 'has_top_wall', 'has_bottom_wall'),
    (1, 0, 'has_right_wall', 'has_left_wall'),
    (0, 1, 'has_bottom_wall', 'has_top_wall')
)


class Maze:
    def __init__(self: Self, x1: int, y1: int,
                 num_rows: int, num_cols: int,
                 cell_size_x: int, cell_size_y: int,
                 win: Window | None = None, seed: float | None = None):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        if seed:
            random.seed(seed)
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()
    
    def __create_cells(self: Self) -> None:
        self.__cells = [[Cell(self.__win) for j in range(self.__num_rows)] for i in range(self.__num_cols)]
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)
    
    def __draw_cell(self: Self, i: int, j: int) -> None:
        x1 = self.__x1 + self.__cell_size_x * i
        y1 = self.__y1 + self.__cell_size_y * j
        x2 = x1 + self.__cell_size_x
        y2 = y1 + self.__cell_size_y
        self.__cells[i][j].draw(x1, y1, x2, y2)
        self.__animate()

    def __animate(self) -> None:
        if  self.__win:
            self.__win.redraw()
            time.sleep(0.001)

    def __break_entrance_and_exit(self: Self) -> None:
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)

    def __visitable(self: Self, x: int, y: int) -> bool:
        return x >= 0 and x < self.__num_cols and y >= 0 and y < self.__num_rows and not self.__cells[x][y].visited

    def __break_walls_r(self: Self, i: int, j: int) -> None:
        current = self.__cells[i][j]
        current.visited = True
        while True:
            to_visit = [
                (dx, dy, curr_wall, next_wall)
                for dx, dy, curr_wall, next_wall in DIRECTIONS
                if self.__visitable(i + dx, j + dy)
            ]
            if len(to_visit) == 0:
                return
            dx, dy, curr_wall, next_wall = to_visit[random.randrange(len(to_visit))]
            next = self.__cells[i + dx][j + dy]
            setattr(current, curr_wall, False)
            setattr(next, next_wall, False)
            self.__draw_cell(i, j)
            self.__draw_cell(i + dx, j + dy)
            self.__break_walls_r(i + dx, j + dy)

    def __reset_cells_visited(self: Self) -> None:
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False

    def solve(self: Self) -> bool:
        return self._solve_r(0, 0)
    
    def _solve_r(self: Self, i: int, j: int) -> bool:
        print(f'enter _solve_r({i}, {j})')
        self.__animate()
        current = self.__cells[i][j]
        current.visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows - 1:
            return True
        for dx, dy, curr_wall, _ in DIRECTIONS:
            print(current, dx, dy, curr_wall,  'visitable:', self.__visitable(i + dx, j + dy), 'wall:', hasattr(current, curr_wall))
            if self.__visitable(i + dx, j + dy) and not getattr(current, curr_wall):
                next = self.__cells[i + dx][j + dy]
                current.draw_move(next)
                if self._solve_r(i + dx, j + dy):
                    return True
                current.draw_move(next, undo=True)
        return False
