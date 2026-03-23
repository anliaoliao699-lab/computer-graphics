# -*- coding: utf-8 -*-
# 题目3：绘制类似下图的多个图形，每个图形的颜色不能跟下图中相同
# 原图：黄色四边形、红色点阵三角形、青色六边形、白色三角形
# 我们改用不同颜色
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math


def display():
    # 清除屏幕及深度缓存
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # ============ 绘制线段（十字线）============
    glColor3f(0.5, 0.5, 0.5)  # 灰色
    glBegin(GL_LINES)
    glVertex2f(-1.0, 0.0)  # 水平线
    glVertex2f(1.0, 0.0)
    glVertex2f(0.0, 1.0)   # 垂直线
    glVertex2f(0.0, -1.0)
    glEnd()

    # ============ 绘制顶点 ============
    glPointSize(10.0)
    glBegin(GL_POINTS)
    glColor3f(0.0, 0.5, 1.0)  # 蓝色（原图红色）
    glVertex2f(0.3, 0.3)
    glColor3f(1.0, 0.5, 0.0)  # 橙色（原图绿色）
    glVertex2f(0.5, 0.6)
    glColor3f(1.0, 0.0, 1.0)  # 紫色（原图蓝色）
    glVertex2f(0.9, 0.9)
    glEnd()

    # ============ 左上：绘制四边形（实心）============
    # 原图黄色，改为蓝色
    glColor3f(0.2, 0.6, 1.0)
    glBegin(GL_QUADS)
    glVertex2f(-0.5, 0.2)
    glVertex2f(-0.5, 0.5)
    glVertex2f(-0.2, 0.5)
    glVertex2f(-0.2, 0.2)
    glEnd()

    # ============ 右上：绘制点阵三角形 ============
    # 原图红色点阵，改为绿色
    glColor3f(0.0, 1.0, 0.3)
    glPointSize(5.0)
    glBegin(GL_POINTS)
    # 用点阵模拟三角形
    cx, cy = 0.6, 0.7  # 三角形顶部中心
    rows = 15
    for row in range(rows):
        y = cy - row * 0.025
        num_points = row + 1
        start_x = cx - row * 0.015
        for col in range(num_points):
            x = start_x + col * 0.03
            glVertex2f(x, y)
    glEnd()

    # ============ 左下：绘制多边形（六边形线框）============
    # 原图青色，改为橙色
    glColor3f(1.0, 0.6, 0.0)
    glPolygonMode(GL_FRONT, GL_LINE)
    glPolygonMode(GL_BACK, GL_FILL)
    glBegin(GL_POLYGON)
    # 六边形顶点
    cx, cy = -0.5, -0.45
    radius = 0.25
    for i in range(6):
        angle = math.pi / 3 * i - math.pi / 6
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        glVertex2f(x, y)
    glEnd()

    # ============ 右下：绘制三角形（实心）============
    # 原图白色，改为紫色
    glColor3f(0.8, 0.2, 0.8)
    glPolygonMode(GL_FRONT, GL_FILL)
    glPolygonMode(GL_BACK, GL_LINE)
    glBegin(GL_TRIANGLES)
    glVertex2f(0.6, -0.3)
    glVertex2f(0.3, -0.7)
    glVertex2f(0.8, -0.7)
    glEnd()

    # 清空缓冲区并将指令送往硬件执行
    glFlush()


if __name__ == "__main__":
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGBA)
    glutInitWindowSize(600, 600)
    glutInitWindowPosition(300, 200)
    glutCreateWindow(b"Q3 - Multiple Shapes")
    glutDisplayFunc(display)
    glutMainLoop()
