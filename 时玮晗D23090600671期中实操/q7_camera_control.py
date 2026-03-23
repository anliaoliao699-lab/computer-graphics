# -*- coding: utf-8 -*-
# 题目7：在场景中添加相机控制功能，可以通过键盘或鼠标来移动视角，
#        添加多个光源，使得场景更为逼真

# ===== 启动前禁用输入法，防止中文输入法拦截WASD =====
import ctypes
import sys
try:
    imm32 = ctypes.windll.imm32
    hwnd = ctypes.windll.user32.GetForegroundWindow()
    imm32.ImmAssociateContext(hwnd, 0)
except Exception:
    pass

import os
os.environ['SDL_IME_SHOW_UI'] = '0'
os.environ['SDL_HINT_IME_INTERNAL_EDITING'] = '1'

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math


def disable_ime_for_window():
    """在pygame窗口创建后，再次禁用输入法"""
    try:
        if sys.platform == 'win32':
            info = pygame.display.get_wm_info()
            hwnd = info.get('window', 0)
            if hwnd:
                imm32 = ctypes.windll.imm32
                imm32.ImmAssociateContext(hwnd, 0)
                print("已禁用输入法，WASD控制正常")
    except Exception as e:
        print(f"禁用输入法失败: {e}，请手动切换到英文输入法")


def init_window(width, height, title):
    pygame.init()
    pygame.display.set_mode((width, height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption(title)
    disable_ime_for_window()
    glEnable(GL_DEPTH_TEST)
    glClearColor(0.1, 0.1, 0.15, 1)


def setup_lighting():
    """启用光照系统（只需调用一次）"""
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_LIGHT1)
    glEnable(GL_LIGHT2)
    glShadeModel(GL_SMOOTH)


def apply_light_positions():
    """在相机变换之后调用，使光源固定在世界坐标中
    
    OpenGL中光源位置会被当前模型视图矩阵变换，
    所以必须在相机变换（gluLookAt）之后、物体绘制之前设置光源位置，
    这样光源才会固定在场景世界坐标中，不会跟随相机移动。
    """
    # 光源0：主方向光（暖白，从右上方照射）
    glLightfv(GL_LIGHT0, GL_POSITION, [5.0, 5.0, 5.0, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 0.95, 0.8, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.15, 0.15, 0.15, 1.0])

    # 光源1：蓝色补光（从左下方照射）
    glLightfv(GL_LIGHT1, GL_POSITION, [-4.0, -2.0, 3.0, 1.0])
    glLightfv(GL_LIGHT1, GL_DIFFUSE, [0.2, 0.3, 0.6, 1.0])
    glLightfv(GL_LIGHT1, GL_SPECULAR, [0.3, 0.3, 0.6, 1.0])

    # 光源2：红色点光源（从后方照射）
    glLightfv(GL_LIGHT2, GL_POSITION, [0.0, 2.0, -5.0, 1.0])
    glLightfv(GL_LIGHT2, GL_DIFFUSE, [0.5, 0.1, 0.1, 1.0])
    glLightfv(GL_LIGHT2, GL_SPECULAR, [0.6, 0.2, 0.2, 1.0])


# ========== 几何体绘制函数 ==========

def draw_sphere(radius, slices, stacks):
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


def draw_torus(inner_r, outer_r, nsides, nrings):
    for i in range(nrings):
        theta0 = float(i) * 2.0 * math.pi / nrings
        theta1 = float(i + 1) * 2.0 * math.pi / nrings
        glBegin(GL_QUAD_STRIP)
        for j in range(nsides + 1):
            phi = float(j) * 2.0 * math.pi / nsides
            cp = math.cos(phi)
            sp = math.sin(phi)
            for t in [theta0, theta1]:
                ct = math.cos(t)
                st = math.sin(t)
                d = outer_r + inner_r * cp
                glNormal3f(ct * cp, st * cp, sp)
                glVertex3f(ct * d, st * d, inner_r * sp)
        glEnd()


def draw_teapot_model():
    """用球体+圆环组合模拟茶壶"""
    glMaterialfv(GL_FRONT, GL_DIFFUSE, [0.6, 0.4, 0.2, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glMaterialfv(GL_FRONT, GL_SHININESS, [80.0])
    draw_sphere(0.8, 32, 32)
    glPushMatrix()
    glTranslatef(0, 0.75, 0)
    draw_sphere(0.35, 20, 20)
    glPopMatrix()
    glPushMatrix()
    glTranslatef(0, 1.0, 0)
    draw_sphere(0.12, 16, 16)
    glPopMatrix()
    glPushMatrix()
    glTranslatef(0.8, 0.2, 0)
    glRotatef(30, 0, 0, 1)
    glScalef(0.6, 0.2, 0.2)
    draw_sphere(0.5, 16, 16)
    glPopMatrix()
    glPushMatrix()
    glTranslatef(-0.85, 0.1, 0)
    glRotatef(90, 0, 1, 0)
    draw_torus(0.08, 0.35, 16, 16)
    glPopMatrix()


def draw_cube():
    vertices = [
        [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
        [-1, -1,  1], [1, -1,  1], [1, 1,  1], [-1, 1,  1],
    ]
    normals = [
        [0, 0, -1], [0, 0, 1], [0, -1, 0],
        [0, 1, 0], [-1, 0, 0], [1, 0, 0],
    ]
    faces = [
        [0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4],
        [2, 3, 7, 6], [0, 3, 7, 4], [1, 2, 6, 5],
    ]
    colors = [
        [0.8, 0.2, 0.2], [0.2, 0.8, 0.2], [0.2, 0.2, 0.8],
        [0.8, 0.8, 0.2], [0.8, 0.2, 0.8], [0.2, 0.8, 0.8]
    ]
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT, GL_AMBIENT_AND_DIFFUSE)
    glBegin(GL_QUADS)
    for i in range(6):
        glNormal3fv(normals[i])
        glColor3fv(colors[i])
        for vertex in faces[i]:
            glVertex3fv(vertices[vertex])
    glEnd()
    glDisable(GL_COLOR_MATERIAL)


def draw_green_sphere():
    glMaterialfv(GL_FRONT, GL_DIFFUSE, [0.3, 0.7, 0.4, 1.0])
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.9, 0.9, 0.9, 1.0])
    glMaterialfv(GL_FRONT, GL_SHININESS, [60.0])
    draw_sphere(0.6, 32, 32)


def draw_floor():
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT, GL_AMBIENT_AND_DIFFUSE)
    glColor3f(0.4, 0.4, 0.4)
    glNormal3f(0, 1, 0)
    glBegin(GL_QUADS)
    glVertex3f(-10, -1.5, -10)
    glVertex3f(10, -1.5, -10)
    glVertex3f(10, -1.5, 10)
    glVertex3f(-10, -1.5, 10)
    glEnd()
    glDisable(GL_COLOR_MATERIAL)


# ========== 相机类 ==========

class Camera:
    def __init__(self):
        self.x = 0.0
        self.y = 1.0
        self.z = 10.0
        self.yaw = -90.0
        self.pitch = 0.0
        self.move_speed = 0.08
        self.mouse_sensitivity = 0.15

    def get_front(self):
        fx = math.cos(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        fy = math.sin(math.radians(self.pitch))
        fz = math.sin(math.radians(self.yaw)) * math.cos(math.radians(self.pitch))
        return fx, fy, fz

    def get_right(self):
        fx, fy, fz = self.get_front()
        rx = fz
        rz = -fx
        length = math.sqrt(rx * rx + rz * rz)
        if length > 0:
            rx /= length
            rz /= length
        return rx, 0.0, rz

    def apply(self):
        fx, fy, fz = self.get_front()
        gluLookAt(
            self.x, self.y, self.z,
            self.x + fx, self.y + fy, self.z + fz,
            0.0, 1.0, 0.0
        )

    def process_keyboard(self, keys):
        fx, fy, fz = self.get_front()
        rx, ry, rz = self.get_right()
        speed = self.move_speed

        if keys[pygame.K_w]:
            self.x += fx * speed
            self.y += fy * speed
            self.z += fz * speed
        if keys[pygame.K_s]:
            self.x -= fx * speed
            self.y -= fy * speed
            self.z -= fz * speed
        if keys[pygame.K_a]:
            self.x += rx * speed
            self.z += rz * speed
        if keys[pygame.K_d]:
            self.x -= rx * speed
            self.z -= rz * speed
        if keys[pygame.K_q]:
            self.y += speed
        if keys[pygame.K_e]:
            self.y -= speed

    def process_mouse(self, dx, dy):
        self.yaw += dx * self.mouse_sensitivity
        self.pitch -= dy * self.mouse_sensitivity
        if self.pitch > 89.0:
            self.pitch = 89.0
        if self.pitch < -89.0:
            self.pitch = -89.0


def main():
    width, height = 800, 600
    init_window(width, height, "Q7 - Camera Control & Multiple Lights")

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, width / height, 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)

    # 只启用光照系统一次
    setup_lighting()

    camera = Camera()
    clock = pygame.time.Clock()
    angle = 0

    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    pygame.mouse.get_rel()

    print("=" * 50)
    print("  相机控制说明：")
    print("  W - 前进    S - 后退")
    print("  A - 左移    D - 右移")
    print("  Q - 上升    E - 下降")
    print("  鼠标移动 - 旋转视角")
    print("  ESC - 退出")
    print("=" * 50)
    print()
    print("提示：如果WASD无响应，请按 Win+空格 切换到英文输入法")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        if not running:
            break

        keys = pygame.key.get_pressed()
        camera.process_keyboard(keys)

        mouse_dx, mouse_dy = pygame.mouse.get_rel()
        camera.process_mouse(mouse_dx, mouse_dy)

        angle += 0.5

        # ===== 渲染流程 =====
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity()

        # 1. 先应用相机变换
        camera.apply()

        # 2. 在相机变换之后设置光源位置
        #    这样光源位置会被相机矩阵变换，从而固定在世界坐标中
        apply_light_positions()

        # 3. 绘制场景物体
        draw_floor()

        glPushMatrix()
        glTranslatef(0, 0, 0)
        glRotatef(angle, 0, 1, 0)
        draw_teapot_model()
        glPopMatrix()

        glPushMatrix()
        glTranslatef(3, 0, 0)
        glRotatef(angle * 0.5, 1, 1, 0)
        draw_cube()
        glPopMatrix()

        glPushMatrix()
        glTranslatef(-3, 0, 0)
        draw_green_sphere()
        glPopMatrix()

        pygame.display.flip()
        clock.tick(60)

    pygame.mouse.set_visible(True)
    pygame.event.set_grab(False)
    pygame.quit()


if __name__ == "__main__":
    main()
