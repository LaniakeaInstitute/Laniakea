"""Draw the three explanatory figures used in the reports with ReportLab."""
from math import sin, pi, log
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import os
base = Path(__file__).resolve().parent
os.chdir(base)
out=Path('figures')
out.mkdir(exist_ok=True)
def fig(name,h):
    global c
    c=Canvas(str(out/(name+'.pdf')),pagesize=(460,h),invariant=True)
    c.setTitle(name)
    c.setFillColor(black)
def txt(x,y,s,align='centre',fs=11):
    c.setFont('Times-Roman',fs)
    if align=='left': c.drawString(x,y,s)
    elif align=='right': c.drawRightString(x,y,s)
    else: c.drawCentredString(x,y,s)
def ln(a,b,x,y,w=0.7,grey=0.0,d=()):
    c.setLineWidth(w);c.setStrokeGray(grey);c.setDash(d);c.line(a,b,x,y);c.setDash([])
def dot(x,y,r=2.2):
    c.circle(x,y,r,stroke=0,fill=1)
def close():
    c.showPage();c.save()
fig('standing-waves',154)
for i in [1,2,3]:
    y=131-50*(i-1)
    txt(8,y-4,('1 half-wave','2 half-waves','3 half-waves')[i-1],'left',12)
    ln(99,y,378,y,.65,.45,(2,2))
    path=c.beginPath()
    path.moveTo(99,y)
    for j in range(1,361):
        path.lineTo(99+279*j/360,y+18*sin(pi*i*j/360))
    c.setLineWidth(1.45);c.setStrokeGray(0);c.drawPath(path)
    for j in range(i+1): dot(99+279*j/i,y,2.7)
    txt(452,y-4,str(100*i)+' Hz','right',12)
close()
fig('reach',177)
x=lambda t:58+381*t/2
y=lambda u:31+119*u
for v,s in [(0,'0'),(.25,'0.25'),(.50,'0.50'),(.75,'0.75'),(1,'1.00')]:
    txt(49,y(v)-3,s,'right')
    ln(x(0),y(v),x(2),y(v),.45,.76)
for t in [0,0.5,1,1.5,2]:
    txt(x(t),17,str(t));ln(x(t),27,x(t),31)
ln(58,31,439,31);ln(58,31,58,150)
txt(58,164,'Remaining range in the original distance units','left',11)
txt(250,2,'Number of doublings before the signal is sent',fs=11)
ln(58,y(.75),439,y(.75),1.05,.1,(4,3))
txt(435,y(.75)+5,'Receiver at 0.75','right')
path=c.beginPath();path.moveTo(x(0),y(1))
for i in range(1,201):
    t=i/100;path.lineTo(x(t),y(2**(-t)))
c.setLineWidth(1.6);c.setStrokeGray(0);c.drawPath(path)
for t in (0,1,2):dot(x(t),y(2**(-t)),2.6)
t=log(4/3)/log(2)
ln(x(t),31,x(t),y(.75),.7,.3,(2,2));dot(x(t),y(.75),2.5)
txt(x(t)-5,54,'Limit','right',10.5);txt(x(t)-5,42,'0.415','right',10.5)
close()
fig('returns',140)
def pos(n):
    return 37+394*n/32
for j,starts in enumerate([[10,20,30],[10*log(3)/log(2),20*log(3)/log(2)],[10*log(5)/log(2)],[10*log(7)/log(2)]]):
    h=118-25*j
    txt(23,h-3.7,str([2,3,5,7][j]),'right',12)
    ln(pos(0),h,pos(32),h,.55,.6)
    for t in starts:
        dot(pos(t),h,2.8)
        txt(pos(t),h+6,('%0.2f'%t).rstrip('0').rstrip('.'),fs=10)
for t in [0,5,10,15,20,25,30]:
    ln(pos(t),22,pos(t),27);txt(pos(t),12,str(t),fs=10.5)
ln(pos(0),27,pos(32),27,.8)
txt(240,0.5,'Elapsed time in seconds',fs=10.5)
close()
