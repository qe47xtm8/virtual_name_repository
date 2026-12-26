import turtle
from tkinter import Tk,simpledialog

root = Tk()
root.withdraw()

depth_inp = int(simpledialog.askstring("","输入递归次数"))

def tree(branch_len, depth):
    if depth == 0:
        return

    # 画当前树枝
    t.forward(branch_len)

    # 右分支
    t.right(30)
    tree(branch_len * 0.7, depth - 1)

    # 左分支
    t.left(60)
    tree(branch_len * 0.7, depth - 1)

    # 回到当前方向和位置
    t.right(30)
    t.backward(branch_len)

t = turtle.Turtle()
t.speed(0)
t.color("brown")
t.left(90)

tree(100, depth_inp)

turtle.done()
