from typing import Self
from graphics import Window
from point import Point
from line import Line


class Cell:
    def __init__(self: Self, window: Window | None = None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win  = window
        self.visited = False

    def draw(self: Self, x1: int, y1: int, x2: int, y2: int) -> None:
        self.__x1 = x1
        self.__x2 = x2
        self.__y1 = y1
        self.__y2 = y2
        a = Point(self.__x1, self.__y1)
        b = Point(self.__x2, self.__y1)
        c = Point(self.__x2, self.__y2)
        d = Point(self.__x1, self.__y2)
        if self.__win:
            self.__win.draw_line(Line(d, a), 'darkgrey' if self.has_left_wall else 'white')
            self.__win.draw_line(Line(b, c), 'darkgrey' if self.has_right_wall else 'white')
            self.__win.draw_line(Line(a, b), 'darkgrey' if self.has_top_wall else 'white')
            self.__win.draw_line(Line(c, d), 'darkgrey' if self.has_bottom_wall else 'white')

    def center(self: Self) -> Point:
        return Point((self.__x1 + self.__x2) // 2, (self.__y1 + self.__y2) // 2)

    def draw_move(self: Self, to_cell: Self, undo=False):
        if self.__win:
            self.__win.draw_line(Line(self.center(), to_cell.center()), 'gray' if undo else 'red')

    def __repr__(self: Self) -> str:
        return (
            "Cell("
            f"left={self.has_left_wall}, "
            f"right={self.has_right_wall}, "
            f"top={self.has_top_wall}, "
            f"bottom={self.has_bottom_wall}, "
            f"visited={self.visited}, "
            f"p1=({self.__x1}, {self.__y1}), p2=({self.__x2}, {self.__y2})"
            ")"
        )