"""
MCU Tesseract — Pygame + PyOpenGL
Controls:
  Mouse drag  → rotate
  1           → IDLE state
  2           → ACTIVE state
  3           → PORTAL state
  ESC / Q     → quit

Install:
  pip install pygame PyOpenGL PyOpenGL_accelerate
"""

import sys
import math
import random
import time

import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ── Window ───────────────────────────────────────────────────────────────────
W, H = 900, 600
FPS  = 60

# ── State configs ────────────────────────────────────────────────────────────
STATES = {
    'idle': {
        'inner_edge': (0.05, 0.27, 0.67),
        'outer_edge': (0.01, 0.13, 0.33),
        'core':       (0.02, 0.20, 0.53),
        'bloom':      (0.00, 0.07, 0.27),
        'pt_int':      0.8,
        'particle':   (0.02, 0.33, 0.73),
        'face_inner': (0.12, 0.47, 0.86),
        'face_outer': (0.05, 0.22, 0.55),
    },
    'active': {
        'inner_edge': (0.00, 0.80, 1.00),
        'outer_edge': (0.00, 0.47, 0.80),
        'core':       (0.00, 0.60, 0.93),
        'bloom':      (0.00, 0.20, 0.40),
        'pt_int':      3.0,
        'particle':   (0.13, 0.87, 1.00),
        'face_inner': (0.20, 0.85, 1.00),
        'face_outer': (0.05, 0.40, 0.75),
    },
    'portal': {
        'inner_edge': (1.00, 1.00, 1.00),
        'outer_edge': (0.27, 0.80, 1.00),
        'core':       (0.67, 0.93, 1.00),
        'bloom':      (0.00, 0.33, 0.67),
        'pt_int':      5.0,
        'particle':   (0.53, 1.00, 1.00),
        'face_inner': (0.85, 0.97, 1.00),
        'face_outer': (0.15, 0.65, 0.90),
    },
}

# ── Helpers ──────────────────────────────────────────────────────────────────
def lerp(a, b, t):
    return a + (b - a) * t

def lerp_col(ca, cb, t):
    return tuple(lerp(a, b, t) for a, b in zip(ca, cb))

# ── Geometry ─────────────────────────────────────────────────────────────────
EDGES = [
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,6),(6,7),(7,4),
    (0,4),(1,5),(2,6),(3,7),
]

FACES = [
    (0,1,2,3),  # back
    (4,5,6,7),  # front
    (0,1,5,4),  # bottom
    (2,3,7,6),  # top
    (0,3,7,4),  # left
    (1,2,6,5),  # right
]

def cube_verts(s):
    return [
        (-s,-s,-s),(s,-s,-s),(s,s,-s),(-s,s,-s),
        (-s,-s, s),(s,-s, s),(s,s, s),(-s,s, s),
    ]

# Face center normals (outward), used for gradient shading
FACE_NORMALS = [
    ( 0, 0,-1),
    ( 0, 0, 1),
    ( 0,-1, 0),
    ( 0, 1, 0),
    (-1, 0, 0),
    ( 1, 0, 0),
]

# ── Draw functions ───────────────────────────────────────────────────────────
def draw_edges(s, color, alpha=1.0):
    verts = cube_verts(s)
    glColor4f(*color, alpha)
    glLineWidth(1.5)
    glBegin(GL_LINES)
    for a, b in EDGES:
        glVertex3fv(verts[a])
        glVertex3fv(verts[b])
    glEnd()


def draw_faces_gradient(s, center_col, edge_col, center_alpha, edge_alpha):
    """
    Each face: bright center vertex + darker edge vertices.
    Simulates a radial gradient using per-vertex colors.
    """
    verts = cube_verts(s)
    glBegin(GL_TRIANGLES)
    for face_idx, face in enumerate(FACES):
        # face center in 3D
        cx = sum(verts[i][0] for i in face) / 4
        cy = sum(verts[i][1] for i in face) / 4
        cz = sum(verts[i][2] for i in face) / 4
        # draw 4 triangles: center → each edge
        n = len(face)
        for k in range(n):
            a = face[k]
            b = face[(k+1) % n]
            # center vertex — bright
            glColor4f(*center_col, center_alpha)
            glVertex3f(cx, cy, cz)
            # edge vertices — dim
            glColor4f(*edge_col, edge_alpha)
            glVertex3fv(verts[a])
            glColor4f(*edge_col, edge_alpha * 0.3)
            glVertex3fv(verts[b])
    glEnd()


def draw_bloom_sphere(radius, color, alpha, slices=20):
    glColor4f(*color, alpha)
    quad = gluNewQuadric()
    gluSphere(quad, radius, slices, slices)
    gluDeleteQuadric(quad)


def draw_particles(positions, color, alpha):
    glPointSize(2.5)
    glColor4f(*color, alpha)
    glBegin(GL_POINTS)
    for p in positions:
        glVertex3fv(p)
    glEnd()


def draw_swirl_planes(t, color, alpha, n=5):
    glColor4f(*color, alpha)
    for i in range(n):
        angle = (i / n) * math.pi + t * 0.6
        glPushMatrix()
        glRotatef(math.degrees(angle), 0, 1, 0)
        glBegin(GL_QUADS)
        glVertex3f(-0.02, -0.47, 0)
        glVertex3f( 0.02, -0.47, 0)
        glVertex3f( 0.02,  0.47, 0)
        glVertex3f(-0.02,  0.47, 0)
        glEnd()
        glPopMatrix()


# ── Particle system ───────────────────────────────────────────────────────────
class Particles:
    def __init__(self, n=120, max_r=0.38):
        self.n = n
        self.phases  = [random.uniform(0, math.pi*2) for _ in range(n)]
        self.radii   = [random.uniform(0.05, max_r)  for _ in range(n)]
        self.speeds  = [0.35 + (i % 7) * 0.04        for i in range(n)]
        self.offsets = [random.uniform(0, math.pi*2) for _ in range(n)]
        self.positions = [(0.0, 0.0, 0.0)] * n

    def update(self, t, eff):
        for i in range(self.n):
            ph = self.phases[i] + t * self.speeds[i] * max(0.4, eff * 0.5)
            r  = self.radii[i]
            x = r * math.cos(ph + self.offsets[i]*0.8) * math.cos(ph*0.5 + self.offsets[i]*0.3)
            y = r * math.sin(ph*0.9 + self.offsets[i]*0.5)
            z = r * math.sin(ph + self.offsets[i]*0.8) * math.cos(ph*0.7 + self.offsets[i]*0.2)
            self.positions[i] = (x, y, z)


# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    pygame.init()
    screen = pygame.display.set_mode((W, H), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("MCU Tesseract  |  1=IDLE  2=ACTIVE  3=PORTAL")
    clock = pygame.time.Clock()

    # OpenGL setup
    glViewport(0, 0, W, H)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(42, W/H, 0.1, 100)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(3.2, 2.0, 3.8,  0, 0, 0,  0, 1, 0)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE)   # additive blending = glow
    glEnable(GL_LINE_SMOOTH)
    glHint(GL_LINE_SMOOTH_HINT, GL_NICEST)
    glEnable(GL_POINT_SMOOTH)
    glDisable(GL_DEPTH_TEST)            # additive blending works best without depth fighting

    # State
    state      = 'idle'
    cur        = {k: v for k, v in STATES['idle'].items()}
    tgt        = {k: v for k, v in STATES['idle'].items()}
    lerp_t     = 1.0

    rot_x, rot_y = 0.15, 0.5
    auto_rot     = True
    dragging     = False
    last_mx = last_my = 0

    t = 0.0
    particles = Particles()

    state_label = {'idle': 'IDLE', 'active': 'ACTIVE', 'portal': 'PORTAL'}

    while True:
        dt = clock.tick(FPS) / 1000.0
        t += dt

        # ── Events ───────────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit(); sys.exit()
            if event.type == KEYDOWN:
                if event.key in (K_ESCAPE, K_q):
                    pygame.quit(); sys.exit()
                if event.key == K_1:
                    state = 'idle';   tgt = dict(STATES['idle']);   lerp_t = 0
                if event.key == K_2:
                    state = 'active'; tgt = dict(STATES['active']); lerp_t = 0
                if event.key == K_3:
                    state = 'portal'; tgt = dict(STATES['portal']); lerp_t = 0
            if event.type == MOUSEBUTTONDOWN and event.button == 1:
                dragging = True; auto_rot = False
                last_mx, last_my = event.pos
            if event.type == MOUSEBUTTONUP and event.button == 1:
                dragging = False
            if event.type == MOUSEMOTION and dragging:
                dx = event.pos[0] - last_mx
                dy = event.pos[1] - last_my
                rot_y += dx * 0.5
                rot_x += dy * 0.4
                rot_x = max(-70, min(70, rot_x))
                last_mx, last_my = event.pos

        # ── Lerp state ───────────────────────────────────────────
        lerp_t = min(1.0, lerp_t + dt * 1.5)
        for key in tgt:
            cv, tv = cur[key], tgt[key]
            if isinstance(cv, tuple):
                cur[key] = lerp_col(cv, tv, lerp_t)
            else:
                cur[key] = lerp(cv, tv, lerp_t)

        flicker = (0.75 + 0.25 * math.sin(t*19) * math.sin(t*43)) if state == 'portal' else 1.0
        eff = cur['pt_int'] * flicker / 5.0   # normalise to 0-1 range

        if auto_rot:
            rot_y += 0.25   # degrees per frame

        particles.update(t, cur['pt_int'] * flicker / 5.0)

        # ── Render ───────────────────────────────────────────────
        glClearColor(0, 0, 0, 1)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glPushMatrix()
        glRotatef(rot_x, 1, 0, 0)
        glRotatef(rot_y, 0, 1, 0)

        # Outer cube faces
        draw_faces_gradient(
            2.2/2,
            cur['face_outer'],
            (0, 0.05, 0.15),
            center_alpha = 0.18 + 0.12 * eff,
            edge_alpha   = 0.04,
        )

        # Outer cube edges
        draw_edges(2.2/2, cur['outer_edge'], alpha=0.6 + 0.4 * eff)

        # Inner cube faces — much brighter
        draw_faces_gradient(
            1.0/2,
            cur['face_inner'],
            (0, 0.02, 0.08),
            center_alpha = 0.45 + 0.45 * eff * flicker,
            edge_alpha   = 0.08,
        )

        # Inner cube edges — the main glow
        draw_edges(1.0/2, cur['inner_edge'], alpha=0.8 + 0.2 * eff)

        # Bloom layers inside inner cube (additive spheres)
        bloom_configs = [
            (0.48, 0.07), (0.38, 0.10), (0.28, 0.14), (0.18, 0.20), (0.09, 0.55)
        ]
        for i, (r, base_op) in enumerate(bloom_configs):
            pulse = math.sin(t * (1.2 + i*0.5) + i*1.1) * 0.06
            col   = cur['bloom'] if i < 3 else cur['core']
            alpha = base_op * eff * flicker
            draw_bloom_sphere(r * (1 + pulse), col, alpha, slices=16)

        # Swirl light shafts
        draw_swirl_planes(t, cur['core'], alpha=0.04 * eff)

        # Particles
        p_alpha = 0.55 * flicker * max(0.3, eff * 0.4)
        draw_particles(particles.positions, cur['particle'], p_alpha)

        # Center bright dot — multiple passes for intensity
        for r, a in [(0.07, 0.9), (0.04, 0.7), (0.02, 1.0)]:
            dot_col = (1.0, 1.0, 1.0) if state == 'portal' else (0.67, 0.87, 1.0)
            pulse   = 0.8 + 0.2 * math.sin(t * 5.3)
            draw_bloom_sphere(r * pulse, dot_col, a * min(1, 0.5 + 0.5*eff), slices=10)

        glPopMatrix()

        # HUD — state label (drawn in 2D overlay)
        pygame.display.set_caption(
            f"MCU Tesseract  |  [{state_label[state]}]  |  1=IDLE  2=ACTIVE  3=PORTAL  |  drag to rotate"
        )

        pygame.display.flip()


if __name__ == '__main__':
    main()