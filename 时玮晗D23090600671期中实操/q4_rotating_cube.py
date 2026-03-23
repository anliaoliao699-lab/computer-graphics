# -*- coding: utf-8 -*-
# 题目4：绘制旋转的彩色立方体，用键盘控制立方体的旋转
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *


# 初始化Pygame窗口
def init_window(width, height, title):
    pygame.init()
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(title)
    glEnable(GL_DEPTH_TEST)
    gluPerspective(45, (width / height), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)


# 立方体的顶点和颜色
def draw_cube():
    vertices = [
        [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],  # 后面
        [-1, -1,  1], [1, -1,  1], [1, 1,  1], [-1, 1,  1],  # 前面
    ]

    colors = [
        [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1]
    ]

    faces = [
        [0, 1, 2, 3],  # 后面
        [4, 5, 6, 7],  # 前面
        [0, 1, 5, 4],  # 底面
        [2, 3, 7, 6],  # 顶面
        [0, 3, 7, 4],  # 左面
        [1, 2, 6, 5],  # 右面
    ]

    glBegin(GL_QUADS)
    for i in range(6):
        glColor3fv(colors[i])
        for vertex in faces[i]:
            glVertex3fv(vertices[vertex])
    glEnd()


def main():
    init_window(800, 600, "Q4 - Rotating Color Cube (Keyboard Control)")
    clock = pygame.time.Clock()
    
    # 旋转角度
    rotate_x = 0
    rotate_y = 0
    auto_rotate = True  # 自动旋转开关
    
    print("控制说明：")
    print("  方向键 上/下：绕X轴旋转")
    print("  方向键 左/右：绕Y轴旋转")
    print("  空格键：暂停/继续自动旋转")
    print("  ESC：退出")

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()
                if event.key == pygame.K_SPACE:
                    auto_rotate = not auto_rotate

        # 键盘持续按键检测
        keys = pygame.key.get_pressed()
        if keys[K_LEFT]:
            rotate_y -= 2
        if keys[K_RIGHT]:
            rotate_y += 2
        if keys[K_UP]:
            rotate_x -= 2
        if keys[K_DOWN]:
            rotate_x += 2

        # 自动旋转
        if auto_rotate:
            rotate_x += 0.5
            rotate_y += 0.8

        # 清除屏幕和深度缓冲
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        # 保存当前矩阵
        glPushMatrix()
        # 应用旋转
        glRotatef(rotate_x, 1, 0, 0)
        glRotatef(rotate_y, 0, 1, 0)
        # 绘制立方体
        draw_cube()
        # 恢复矩阵
        glPopMatrix()
        
        # 更新窗口
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
