# -*- coding: utf-8 -*-
# 题目2：生成一个旋转的、实心的水壶，并使得图像输出的画面铺满整个电脑屏幕
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

# 旋转角度变量
angle = 0.0


def drawFunc():
    global angle
    # 清除屏幕及深度缓存
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    # 每帧重置模型视图矩阵，避免累计旋转误差
    glLoadIdentity()
    # 设置绕轴旋转（使用角度变量）
    glRotatef(angle, 1, 1, 0)
    # 绘制实心茶壶
    glutSolidTeapot(0.5)
    # 双缓冲模式下用 glutSwapBuffers 替代 glFlush
    glutSwapBuffers()
    # 更新旋转角度
    angle += 0.5
    if angle >= 360.0:
        angle -= 360.0


if __name__ == "__main__":
    glutInit()
    # 改为双缓冲模式（GLUT_DOUBLE），更规范，避免画面闪烁
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA | GLUT_DEPTH)
    glutInitWindowSize(800, 600)
    glutCreateWindow(b"Q2 - Rotating Solid Teapot")
    # 设置全屏显示
    glutFullScreen()
    # 启用深度测试
    glEnable(GL_DEPTH_TEST)
    glutDisplayFunc(drawFunc)
    # 设置空闲回调函数，实现持续旋转
    glutIdleFunc(drawFunc)
    glutMainLoop()
