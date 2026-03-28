#!/usr/bin/env python3
"""complex_math - Complex number operations."""
import sys, math

class Complex:
    def __init__(self, r=0, i=0): self.r=r; self.i=i
    def __repr__(self):
        if self.i==0: return f"{self.r:.6g}"
        if self.r==0: return f"{self.i:.6g}i"
        sign="+" if self.i>0 else "-"
        return f"{self.r:.6g} {sign} {abs(self.i):.6g}i"
    def __add__(s,o): return Complex(s.r+o.r, s.i+o.i)
    def __sub__(s,o): return Complex(s.r-o.r, s.i-o.i)
    def __mul__(s,o): return Complex(s.r*o.r-s.i*o.i, s.r*o.i+s.i*o.r)
    def __truediv__(s,o):
        d=o.r**2+o.i**2; return Complex((s.r*o.r+s.i*o.i)/d, (s.i*o.r-s.r*o.i)/d)
    def abs(self): return math.sqrt(self.r**2+self.i**2)
    def arg(self): return math.atan2(self.i, self.r)
    def conj(self): return Complex(self.r, -self.i)
    def pow(self, n):
        r=self.abs()**n; theta=self.arg()*n
        return Complex(r*math.cos(theta), r*math.sin(theta))
    def roots(self, n):
        r=self.abs()**(1/n); theta=self.arg()
        return [Complex(r*math.cos((theta+2*math.pi*k)/n), r*math.sin((theta+2*math.pi*k)/n)) for k in range(n)]
    def exp(self): return Complex(math.exp(self.r)*math.cos(self.i), math.exp(self.r)*math.sin(self.i))
    @staticmethod
    def parse(s):
        s=s.replace(" ","").replace("i","j")
        c=complex(s); return Complex(c.real, c.imag)

if __name__=="__main__":
    if len(sys.argv)<2: print("Usage: complex_math.py <add|mul|div|abs|roots> z1 [z2]"); sys.exit(1)
    cmd=sys.argv[1]; z1=Complex.parse(sys.argv[2])
    if cmd in("add","mul","div"):
        z2=Complex.parse(sys.argv[3])
        ops={"add":z1+z2,"mul":z1*z2,"div":z1/z2}; print(ops[cmd])
    elif cmd=="abs": print(f"|z| = {z1.abs():.6f}, arg = {math.degrees(z1.arg()):.2f}°")
    elif cmd=="roots":
        n=int(sys.argv[3])
        for i,r in enumerate(z1.roots(n)): print(f"  root {i}: {r}")
    elif cmd=="pow": print(z1.pow(int(sys.argv[3])))
