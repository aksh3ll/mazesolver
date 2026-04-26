from typing import Self
from tkinter import Canvas
from point import Point

class Line:
    def __init__(self, a: Point, b: Point):
        self.a = a
        self.b = b

    def draw(self: Self, canvas: Canvas, fill_color: str) -> None:
        canvas.create_line(self.a.x, self.a.y, self.b.x, self.b.y, fill=fill_color, width=2)
