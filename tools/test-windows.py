"""Windows smoke test. Briefly shows test windows on every monitor."""
import ctypes as c
from ctypes.wintypes import RECT, HMONITOR, HDC, LPARAM
import sys

u = c.windll.user32
u.SetThreadDpiAwarenessContext(-4)
monitors = []


@c.WINFUNCTYPE(c.c_int, HMONITOR, HDC, c.POINTER(RECT), LPARAM)
def collect(monitor, dc, rect, data):
    class Info(c.Structure):
        _fields_ = [('size', c.c_uint), ('screen', RECT), ('work', RECT),
                    ('flags', c.c_uint)]
    info = Info()
    info.size = c.sizeof(info)
    if u.GetMonitorInfoW(c.c_void_p(monitor), c.byref(info)):
        monitors.append(info)
    return 1


def bounds(hwnd):
    r = RECT()
    assert u.GetWindowRect(hwnd, c.byref(r))
    return r.left, r.top, r.right - r.left, r.bottom - r.top


def check(info, mode):
    r, a = info.screen, info.work
    screen = r.left, r.top, r.right - r.left, r.bottom - r.top
    normal = a.left + 72, a.top + 64, 640, 480
    start = screen if mode == 'full' else normal
    h = u.CreateWindowExW(0, 'STATIC', 'Placement test', 0x00cf0000,
                          *start, 0, 0, 0, 0)
    assert h
    try:
        u.ShowWindow(h, 3 if mode == 'max' else 8)
        if mode == 'max':
            assert u.IsZoomed(h)
        elif mode == 'disabled':
            assert bounds(h) == normal, bounds(h)
        elif mode == 'normal':
            x, y, w, height = bounds(h)
            assert abs(2*x+w-a.left-a.right) < 24, bounds(h)
            assert abs(2*y+height-a.top-a.bottom) < 24, bounds(h)
        else:
            if mode == 'borderless':
                u.SetWindowLongW(h, -16, 0x14000000)
            if mode != 'full':
                assert u.SetWindowPos(h, 0, *screen, 0x34)
            assert bounds(h) == screen, (mode, screen, bounds(h))
        print(mode, bounds(h), 'OK')
    finally:
        u.DestroyWindow(h)


u.EnumDisplayMonitors(0, 0, collect, 0)
assert monitors
for monitor in monitors:
    for mode in sys.argv[1:] or ['normal', 'full', 'transition', 'borderless', 'max']:
        check(monitor, mode)
