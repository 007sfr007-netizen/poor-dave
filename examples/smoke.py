import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
from davekit import *
def a(p,t,s): room(p,t); clock(p,250,800,"6:59"); sleeper(p,t); zz(p,t,330,1180)
def b(p,t,s):
    sky(p,t); neighbor(p,290,920,t,'angry' if t<s.at[1] else 'meh',point=t<s.at[1])
    with at(p,730,1520,1.15): flybed(p,t)
    bub(p,650,650,"DAVE!" if s.lang=='en' else "DAVE!",ss(.1,.25,t)*(1-ss(s.at[1]-.1,s.at[1],t)),-1,RED); bub(p,690,1130,"I was ASLEEP!" if s.lang=='en' else "UYUYORDUM!",ss(s.at[1],s.at[1]+.12,t),-1)
def c(p,t,s): sky(p,t,200); endcard(p,t,s.lang)
Episode(999,[Scene([('N',"This is Dave.","Bu Dave.")],a,music='calm'),Scene([('NEIGHBOR',"Dave! Was this you?!","Dave! Bunu sen mi yaptın?"),('DAVE',"I was asleep!","Ben uyuyordum!")],b,cap=False,music='chase'),Scene([('N',"Poor Dave.","Zavallı Dave.")],c,gap=1.2)],
 [(0,.2,'pop'),(1,0,'crash'),(1,0,'wind'),(1,lambda s:s.at[1],'pop'),(2,0,'thud')]).main()
