# -*- coding: utf-8 -*-
# 题目5：生成一个更具真实性的光照场景，包括多个图形，受多个光源照射
import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math


def init_window(width, height, title):
    pygame.init()
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(title)
    glEnable(GL_DEPTH_TEST)
    gluPerspective(45, (width / height), 0.1, 50.0)
    glTranslatef(0.0, 0.0, -8)


def setup_lighting():
    glEnable(GL_LIGHTING)

    # ===== 光源0：主光源（暖白色，右上方）=====
    glEnable(GL_LIGHT0)
    glLightfv(GL_LIGHT0, GL_POSITION, [2.0, 3.0, 2.0, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 0.9, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.2, 0.2, 0.2, 1.0])

    # ===== 光源1：蓝色补光（左下方）=====
    glEnable(GL_LIGHT1)
    glLightfv(GL_LIGHT1, GL_POSITION, [-3.0, -1.0, 2.0, 1.0])
    glLightfv(GL_LIGHT1, GL_DIFFUSE, [0.3, 0.3, 0.6, 1.0])
    glLightfv(GL_LIGHT1, GL_SPECULAR, [0.5, 0.5, 0.8, 1.0])
    glLightfv(GL_LIGHT1, GL_AMBIENT, [0.05, 0.05, 0.1, 1.0])


def draw_sphere(radius, slices, stacks):
    """手动绘制球体"""
    for i in range(stacks):
        lat0 = math.pi * (-0.5 + float(i) / stacks)
        z0 = radius * math.sin(lat0)
        zr0 = radius * math.cos(lat0)
        lat1 = math.pi * (-0.5 + float(i + 1) / stacks)
        z1 = radius * math.sin(lat1)
        zr1 = radius * math.cos(lat1)

        glBegin(GL_QUAD_STRIP)
        for j in range(slices + 1):
            lng = 2 * math.pi * float(j) / slices
            x = math.cos(lng)
            y = math.sin(lng)
            glNormal3f(x * zr0 / radius, y * zr0 / radius, z0 / radius)
            glVertex3f(x * zr0, y * zr0, z0)
            glNormal3f(x * zr1 / radius, y * zr1 / radius, z1 / radius)
            glVertex3f(x * zr1, y * zr1, z1)
        glEnd()


def draw_torus(inner_radius, outer_radius, nsides, nrings):
    """手动绘制圆环"""
    for i in range(nrings):
        theta = float(i) * 2.0 * math.pi / nrings
        theta1 = float(i + 1) * 2.0 * math.pi / nrings
        glBegin(GL_QUAD_STRIP)
        for j in range(nsides + 1):
            phi = float(j) * 2.0 * math.pi / nsides
            cos_phi = math.cos(phi)
            sin_phi = math.sin(phi)
            for t in [theta, theta1]:
                cos_t = math.cos(t)
                sin_t = math.sin(t)
                dist = outer_radius + inner_radius * cos_phi
                glNormal3f(cos_t * cos_phi, sin_t * cos_phi, sin_phi)
                glVertex3f(cos_t * dist, sin_t * dist, inner_radius * sin_phi)
        glEnd()


def draw_cube_solid(size):
    """手动绘制立方体"""
    s = size / 2.0
    faces = [
        ([0, 0, -1], [[-s, -s, -s], [s, -s, -s], [s, s, -s], [-s, s, -s]]),
        ([0, 0, 1],  [[-s, -s, s], [-s, s, s], [s, s, s], [s, -s, s]]),
        ([0, -1, 0], [[-s, -s, -s], [-s, -s, s], [s, -s, s], [s, -s, -s]]),
        ([0, 1, 0],  [[-s, s, -s], [s, s, -s], [s, s, s], [-s, s, s]]),
        ([-1, 0, 0], [[-s, -s, -s], [-s, s, -s], [-s, s, s], [-s, -s, s]]),
        ([1, 0, 0],  [[s, -s, -s], [s, -s, s], [s, s, s], [s, s, -s]]),
    ]
    glBegin(GL_QUADS)
    for normal, verts in faces:
        glNormal3fv(normal)
        for v in verts:
            glVertex3fv(v)
    glEnd()


def draw_teapot_model():
    """用球体+圆环+小球组合模拟茶壶"""
    # 茶壶材质：红棕色
    glMaterialfv(GL_FRONT, GL_DIFFUSE, [0.7, 0.3, 0.2, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glMaterialfv(GL_FRONT, GL_SHININESS, [80.0])

    # 壶身
    draw_sphere(0.8, 32, 32)
    # 壶盖
    glPushMatrix()
    glTranslatef(0, 0.75, 0)
    draw_sphere(0.35, 20, 20)
    glPopMatrix()
    # 壶盖顶部
    glPushMatrix()
    glTranslatef(0, 1.0, 0)
    draw_sphere(0.12, 16, 16)
    glPopMatrix()
    # 壶嘴
    glPushMatrix()
    glTranslatef(0.8, 0.2, 0)
    glRotatef(30, 0, 0, 1)
    glScalef(0.6, 0.2, 0.2)
    draw_sphere(0.5, 16, 16)
    glPopMatrix()
    # 壶把手
    glPushMatrix()
    glTranslatef(-0.85, 0.1, 0)
    glRotatef(90, 0, 1, 0)
    draw_torus(0.08, 0.35, 16, 16)
    glPopMatrix()


def draw_cube_object():
    """绘制蓝色立方体"""
    glMaterialfv(GL_FRONT, GL_DIFFUSE, [0.2, 0.5, 0.8, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.8, 0.8, 0.8, 1.0])
    glMaterialfv(GL_FRONT, GL_SHININESS, [50.0])
    draw_cube_solid(1.2)


def main():
    init_window(800, 600, "Q5 - Lighting Scene with Teapot and Cube")
    setup_lighting()
    clock = pygame.time.Clock()
    angle = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                quit()

        angle += 0.5
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # 茶壶（左侧）
        glPushMatrix()
        glTranslatef(-2.0, 0.0, 0.0)
        glRotatef(angle, 0, 1, 0)
        draw_teapot_model()
        glPopMatrix()

        # 立方体（右侧）
        glPushMatrix()
        glTranslatef(2.5, 0.0, 0.0)
        glRotatef(angle * 0.7, 1, 1, 0)
        draw_cube_object()
        glPopMatrix()

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()
