from graphics import Window
from maze import Maze


def main():
    win = Window(800, 600)
    m = Maze(40, 40, 20, 30, 24, 24, win)
    result = m.solve()
    print('result:', result)
    win.wait_for_close()


main()
