#!/usr/bin/env python3
"""Spring-mass system (Hooke's law + damping)."""
import sys, math
k=float(sys.argv[1]) if len(sys.argv)>1 else 10; d=0.3; m=1; x=2; v=0; dt=0.01
print(f"Spring: k={k}, damping={d}, mass={m}, x0={x}")
W=50
for t in range(500):
    a=(-k*x-d*v)/m; v+=a*dt; x+=v*dt
    if t%25==0:
        pos=int((x+3)/6*W); pos=max(0,min(W-1,pos))
        bar=' '*pos+'●'+' '*(W-1-pos)
        print(f"t={t*dt:4.1f} x={x:+6.3f} |{bar}|")
