#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-only
"""Draws the app icon: the keys of a keyboard on a ribbon in the wind, warm to cool, lit from above.
   icon.py <heliboard res folder> <preview.svg>  writes the Android drawables and a preview."""
import math, sys, colorsys
STOPS = [(-.05,'FFB42E'),(.2,'FF6A3D'),(.4,'F0397E'),(.6,'9A45E8'),(.8,'3D7BF5'),(1.05,'1CC9C0')]
rgb = lambda h: [int(h[i:i+2],16) for i in (0,2,4)]
hexa = lambda c: ''.join('%02X' % max(0,min(255,round(v))) for v in c)
def mix(a,b,t): return [x+(y-x)*t for x,y in zip(a,b)]
def ramp(t):
    for (p,c),(q,d) in zip(STOPS,STOPS[1:]):
        if t <= q: return mix(rgb(c),rgb(d),max(0,(t-p)/(q-p)))
    return rgb(STOPS[-1][1])
# the ribbon: its middle line, and how far its rows are apart (nearer = larger)
def mid(x): return 56 - 6.2*math.sin((x-22)/72*2*math.pi*.86) - (x-54)*.04
def frame(x, off):
    d = (mid(x+.01)-mid(x-.01))/.02; n = math.hypot(1,d); s = 1 + .07*math.sin((x-20)/108*2*math.pi)
    return x - d/n*off*s, mid(x) + off*s/n, math.atan(d), s
def shape(u0,u1,v0,v1,dy=0,n=4.2,steps=44):
    """a superellipse in the ribbon's own coordinates, bent with it"""
    raw=[]; cu,cv,ru,rv=(u0+u1)/2,(v0+v1)/2,(u1-u0)/2,(v1-v0)/2
    r=min(ru,rv)
    for i in range(steps):
        t=2*math.pi*i/steps; c,s=math.cos(t),math.sin(t)
        e=lambda w: math.copysign(abs(w)**(2/n),w)
        x=e(c)*r+math.copysign(ru-r,c)*(abs(c)>1e-9); y=e(s)*r+math.copysign(rv-r,s)*(abs(s)>1e-9)
        raw.append((cu+x,cv+y))
    # long straight sides follow the ribbon too
    out=[]
    for (a,b),(c,d) in zip(raw,raw[1:]+raw[:1]):
        k=max(1,int(abs(c-a)/2.5))
        for j in range(k):
            px,py,_,_=frame(a+(c-a)*j/k,b+(d-b)*j/k); out.append((px,py+dy))
    return out
path=lambda p:'M'+'L'.join('%.2f,%.2f'%q for q in p)+'Z'
items=[]   # (path, gradient top colour, bottom colour, y0, y1, alpha)
def key(u0,u1,v0,v1,t,light=0.):
    c=mix(ramp(t),[255,255,255],light); p=shape(u0,u1,v0,v1); ys=[q[1] for q in p]; a,b=min(ys),max(ys)
    items.append((path(shape(u0-.3,u1+.3,v0,v1+.4,2.1)),'0A0524','0A0524',a,b,.38))          # shadow
    items.append((path(shape(u0,u1,v0,v1,1.1)),hexa(mix(c,[20,0,50],.45)),hexa(mix(c,[20,0,50],.6)),a,b,1))  # side
    items.append((path(p),hexa(mix(c,[255,255,255],.75)),hexa(mix(c,[255,255,255],.1)),a,b,1))  # lit rim
    q=shape(u0+.35,u1-.35,v0+.75,v1-.2)
    items.append((path(q),hexa(mix(c,[255,255,255],.14)),hexa(mix(c,[60,0,70],.16)),a,b,1))
W=13.2; G=1.9
for row,(v,shift) in enumerate(((-15.2,0),(0,5.2))):
    for i in range(-1,9):
        u=-6+shift+i*(W+G); key(u,u+W,v-6.7,v+6.7,(u+W/2)/108,.0 if row else .06)
v=15.2
key(-13,14.6,v-6.7,v+6.7,.05); key(16.5,30.1,v-6.7,v+6.7,.23); key(32,77.6,v-6.7,v+6.7,.5,.9); key(79.5,93.1,v-6.7,v+6.7,.8); key(95,122,v-6.7,v+6.7,1.0)
BG=('2B1B6B','120A33')
def svg():
    o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108"><defs><radialGradient id="b" cx=".5" cy=".35" r=".8"><stop offset="0" stop-color="#%s"/><stop offset="1" stop-color="#%s"/></radialGradient>'%BG]
    for i,(p,a,b,y0,y1,al) in enumerate(items): o.append(f'<linearGradient id="g{i}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{y0:.2f}" y2="{y1:.2f}"><stop offset="0" stop-color="#{a}"/><stop offset="1" stop-color="#{b}"/></linearGradient>')
    o.append('</defs><rect width="108" height="108" fill="url(#b)"/>')
    for i,it in enumerate(items): o.append(f'<path d="{it[0]}" fill="url(#g{i})" fill-opacity="{it[5]}"/>')
    return ''.join(o)+'</svg>'
HEAD='<?xml version="1.0" encoding="utf-8"?>\n<!-- Etesian: made by brand/icon.py. SPDX-License-Identifier: GPL-3.0-only -->\n<vector xmlns:android="http://schemas.android.com/apk/res/android" xmlns:aapt="http://schemas.android.com/aapt"\n    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">\n'
def fore():
    o=[HEAD]
    for p,a,b,y0,y1,al in items:
        if al<1: o.append(f'<path android:pathData="{p}" android:fillColor="#{a}" android:fillAlpha="{al}"/>\n')
        else: o.append(f'<path android:pathData="{p}"><aapt:attr name="android:fillColor"><gradient android:type="linear" android:startX="0" android:endX="0" android:startY="{y0:.2f}" android:endY="{y1:.2f}" android:startColor="#{a}" android:endColor="#{b}"/></aapt:attr></path>\n')
    return ''.join(o)+'</vector>\n'
back=HEAD+f'<path android:pathData="M0,0h108v108h-108z"><aapt:attr name="android:fillColor"><gradient android:type="radial" android:centerX="54" android:centerY="38" android:gradientRadius="86" android:startColor="#{BG[0]}" android:endColor="#{BG[1]}"/></aapt:attr></path>\n</vector>\n'
mono=HEAD+''.join(f'<path android:pathData="{it[0]}" android:fillColor="#FFFFFF"/>\n' for it in [i for i in items if i[5]==1][1::3])+'</vector>\n'
open(sys.argv[2],'w').write(svg())
if sys.argv[1]!='-':
    for n,t in (('drawable/ic_launcher_foreground',fore()),('drawable-v24/ic_launcher_background',back),('drawable/ic_launcher_monochrome',mono)): open(f'{sys.argv[1]}/{n}.xml','w').write(t)
