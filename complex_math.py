#!/usr/bin/env python3
"""Complex math — arithmetic, polar form, roots of unity, Mandelbrot."""
import sys, math

class C:
    def __init__(self, r=0, i=0): self.r, self.i = r, i
    def __add__(s, o): return C(s.r+o.r, s.i+o.i)
    def __sub__(s, o): return C(s.r-o.r, s.i-o.i)
    def __mul__(s, o): return C(s.r*o.r-s.i*o.i, s.r*o.i+s.i*o.r)
    def __truediv__(s, o):
        d = o.r**2+o.i**2; return C((s.r*o.r+s.i*o.i)/d, (s.i*o.r-s.r*o.i)/d)
    def __abs__(s): return math.sqrt(s.r**2+s.i**2)
    def __repr__(s): return f"{s.r:.4f}{'+' if s.i>=0 else ''}{s.i:.4f}i"
    def conj(s): return C(s.r, -s.i)
    def polar(s): return abs(s), math.atan2(s.i, s.r)
    @staticmethod
    def from_polar(r, t): return C(r*math.cos(t), r*math.sin(t))

def roots_of_unity(n):
    return [C.from_polar(1, 2*math.pi*k/n) for k in range(n)]

def mandelbrot(cr, ci, max_iter=100):
    z = C(0, 0); c = C(cr, ci)
    for i in range(max_iter):
        if abs(z) > 2: return i
        z = z*z + c
    return max_iter

def mandelbrot_ascii(x1=-2, x2=1, y1=-1.2, y2=1.2, w=72, h=24):
    chars = " .:-=+*#%@"
    for row in range(h):
        line = ""
        ci = y1 + (y2-y1)*row/h
        for col in range(w):
            cr = x1 + (x2-x1)*col/w
            n = mandelbrot(cr, ci, 50)
            line += chars[min(n, len(chars)-1)]
        print(line)

def cli():
    if len(sys.argv) < 2:
        print("Usage: complex_math <cmd> [args]"); print("  roots N | mandelbrot | calc R1 I1 op R2 I2"); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "roots":
        for i, r in enumerate(roots_of_unity(int(sys.argv[2]))): print(f"  ω^{i} = {r}")
    elif cmd == "mandelbrot": mandelbrot_ascii()
    elif cmd == "calc":
        a, b = C(float(sys.argv[2]),float(sys.argv[3])), C(float(sys.argv[5]),float(sys.argv[6]))
        op = sys.argv[4]
        r = {"+":a+b,"-":a-b,"*":a*b,"/":a/b}.get(op)
        print(f"{a} {op} {b} = {r}")

if __name__ == "__main__": cli()
