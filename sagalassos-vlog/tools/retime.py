"""Voice timing: raw takes -> 80 s film. c = main take, e = location line inserted after paragraph 1."""
PIECES=[("c",0,20.85),("e",.10,7.6),("c",21.72,31.06),("c",31.90,49.22),("c",50.12,64.02),("c",64.78,73.02),("c",73.76,78.90)]
GAP=.55; END=79.0
S=sum(b-a for _,a,b in PIECES)/(END-GAP*(len(PIECES)-1))
OUT=[];_t=0
for k,a,b in PIECES: OUT.append((k,a,b,_t)); _t+=(b-a)/S+GAP
HK=.9                      # hook shots: 0.9 s each instead of 1.0
def film(x,k="c"):
    """raw take time -> film time (inside pauses: snapped toward the nearer line)"""
    if k=="c" and x<=3.0: return round(x*HK,3)
    if k=="c" and x>=79: return round(80-(80-x)*1.0,3)
    P=[p for p in OUT if p[0]==k]
    for i,(_,a,b,t) in enumerate(P):
        if a<=x<=b: return round(t+(x-a)/S,3)
        if x<a:
            pb,pe=P[i-1][2],P[i-1][3]+(P[i-1][2]-P[i-1][1])/S
            return round(pe,3) if x-pb<(a-pb)*.3 else round(max(t-(a-x),t-GAP),3)
    return round(P[-1][3]+(P[-1][2]-P[-1][1])/S+(x-P[-1][2]),3)
