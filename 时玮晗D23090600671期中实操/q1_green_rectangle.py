# -*- coding: utf-8 -*-
# 题目1：生成一个长方形，并用绿色表示
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


def display():
    # 清除屏幕及深度缓存
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    # 设置绿色
    glColor3f(0.0, 1.0, 0.0)
    # 开始绘制四边形（长方形）
    glBegin(GL_QUADS)
    # 绘制四个顶点（宽0.8，高0.4的长方形）
    glVertex3f(-0.4, -0.2, 0.0)
    glVertex3f(0.4, -0.2, 0.0)
    glVertex3f(0.4, 0.2, 0.0)
    glVertex3f(-0.4, 0.2, 0.0)
    glEnd()
    glFlush()


if __name__ == "__main__":
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGBA)
    glutInitWindowSize(600, 400)
    glutInitWindowPosition(300, 200)
    glutCreateWindow(b"Q1 - Green Rectangle")
    glutDisplayFunc(display)
    glutMainLoop()
