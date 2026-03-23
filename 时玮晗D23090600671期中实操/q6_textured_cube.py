# -*- coding: utf-8 -*-
# 题目6：绘制一个带有绿色草地纹理的立方体
# 如果有 grass.jpg 放在同目录下会加载它，否则自动生成绿色草地纹理
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import os
import struct
import random


def init_window(width, height, title):
    pygame.init()
    screen = pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(title)
    glEnable(GL_DEPTH_TEST)
    # 禁用光照，防止纹理颜色被覆盖
    glDisable(GL_LIGHTING)
    gluPerspective(45, (width / height), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -5)
    return screen


def create_grass_surface(size=256):
    """用pygame创建一个草地纹理Surface"""
    surface = pygame.Surface((size, size))
    for y in range(size):
        for x in range(size):
            r = random.randint(20, 70)
            g = random.randint(100, 200)
            b = random.randint(10, 50)
            surface.set_at((x, y), (r, g, b))
    return surface


def load_texture(image_path):
    """加载纹理到OpenGL"""
    if os.path.exists(image_path):
        surface = pygame.image.load(image_path)
        print(f"成功加载纹理: {image_path}")
    else:
        print(f"未找到 {image_path}，自动生成草地纹理...")
        surface = create_grass_surface(256)

    # 转换为RGBA格式
    surface = surface.convert_alpha()
    w, h = surface.get_size()

    # 获取像素数据 - 使用RGBA格式
    texture_data = pygame.image.tostring(surface, "RGBA", True)

    # 生成并绑定纹理
    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)

    # 上传纹理数据
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, w, h, 0, GL_RGBA,
                 GL_UNSIGNED_BYTE, texture_data)

    # 设置纹理参数
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)

    # 启用纹理
    glEnable(GL_TEXTURE_2D)

    # 纹理环境：直接用纹理颜色替换，不混合顶点颜色
    glTexEnvi(GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_DECAL)

    return texture_id


def draw_textured_cube():
    # 8个顶点
    v = [
        [-1, -1, -1],  # 0
        [ 1, -1, -1],  # 1
        [ 1,  1, -1],  # 2
        [-1,  1, -1],  # 3
        [-1, -1,  1],  # 4
        [ 1, -1,  1],  # 5
        [ 1,  1,  1],  # 6
        [-1,  1,  1],  # 7
    ]

    # 6个面，每个面4个顶点索引 + 对应纹理坐标
    faces = [
        # 前面 (z=1)
        ([4, 5, 6, 7], [(0,0), (1,0), (1,1), (0,1)]),
        # 后面 (z=-1)
        ([1, 0, 3, 2], [(0,0), (1,0), (1,1), (0,1)]),
        # 顶面 (y=1)
        ([3, 7, 6, 2], [(0,0), (1,0), (1,1), (0,1)]),
        # 底面 (y=-1)
        ([4, 0, 1, 5], [(0,0), (1,0), (1,1), (0,1)]),
        # 右面 (x=1)
        ([5, 1, 2, 6], [(0,0), (1,0), (1,1), (0,1)]),
        # 左面 (x=-1)
        ([0, 4, 7, 3], [(0,0), (1,0), (1,1), (0,1)]),
    ]

    glColor4f(1.0, 1.0, 1.0, 1.0)

    glBegin(GL_QUADS)
    for indices, texcoords in faces:
        for i in range(4):
            glTexCoord2f(texcoords[i][0], texcoords[i][1])
            glVertex3f(v[indices[i]][0], v[indices[i]][1], v[indices[i]][2])
    glEnd()


def main():
    screen = init_window(800, 600, "Q6 - Textured Cube with Grass")
    texture_id = load_texture("grass.jpg")

    clock = pygame.time.Clock()
    angle_x = 0
    angle_y = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()

        angle_x += 0.3
        angle_y += 0.5

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glPushMatrix()
        glRotatef(angle_x, 1, 0, 0)
        glRotatef(angle_y, 0, 1, 0)
        draw_textured_cube()
        glPopMatrix()

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
