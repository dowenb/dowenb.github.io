"""Draws the category cartoons and the avatar into assets/img. Run: python3 tools/draw.py

The drawing kit comes from the portfolio (dowenb/fullsnacktester.com), as do peek, writing and speaking.svg."""
import math,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
O="#24123F"; Y="#FFB703"; Y2="#FFC733"; R="#D62839"; R2="#E04455"; T="#0B7A75"; T2="#14918B"; C="#FFF4DC"; P="#6B2C91"; P2="#7F3BA8"
SK="#F7C9A6"; HA="#8C4526"; BE="#B4572B"; SH="#43306F"; FL="#3B2660"
F='font-family="Trebuchet MS,Verdana,sans-serif" font-weight="700" text-anchor="middle"'
W,H=720,380
edge="M-95 -125l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10l9.5 -10l9.5 10Q82 0 95 125l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10l-9.5 10l-9.5 -10Q-82 0 -95 -125Z"   # torn top and bottom of a snack packet
def g(s,x=0,y=0,r=0,k=1): return f'<g transform="translate({x} {y}) rotate({r}) scale({k})">{s}</g>'
def burst(a,b,cx,cy):
    s=f'<rect width="{W}" height="{H}" fill="{a}"/>'
    for i in range(0,36,2):
        p=[(cx+1200*math.cos(math.radians(d)),cy+1200*math.sin(math.radians(d))) for d in(i*10,i*10+10)]
        s+=f'<path d="M{cx} {cy}L{p[0][0]:.0f} {p[0][1]:.0f}L{p[1][0]:.0f} {p[1][1]:.0f}Z" fill="{b}"/>'
    return s
def ln(d,c,w,o=10): return f'<path d="{d}" fill="none" stroke="{O}" stroke-width="{w+o}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def sh(d,c,w=6): return f'<path d="{d}" fill="{c}" stroke="{O}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def ci(x,y,r,c,w=6): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{O}" stroke-width="{w}"/>'
def bug(c=T): return f'<path d="M-20 -14L-38 -26M-22 2H-42M-20 16L-38 30M20 -14L38 -26M22 2H42M20 16L38 30M-7 -32L-16 -46M7 -32L16 -46" stroke="{O}" stroke-width="5" stroke-linecap="round"/><circle cy="-25" r="13" fill="{O}"/><ellipse cy="5" rx="23" ry="29" fill="{c}" stroke="{O}" stroke-width="4"/><path d="M0 -23V33" stroke="{O}" stroke-width="4"/><g fill="{O}"><circle cx="-10" cy="-5" r="4"/><circle cx="10" cy="-5" r="4"/><circle cx="-10" cy="14" r="4"/><circle cx="10" cy="14" r="4"/></g>'
def packet(c,t="",seam="#fff"): return f'<path d="{edge}" fill="{c}" stroke="{O}" stroke-width="7" stroke-linejoin="round"/><path d="M-90 -100H90M-90 100H90" stroke="{seam}" stroke-width="4" stroke-dasharray="8 7"/><circle cy="2" r="60" fill="{C}"/>{t}'
def ben(look=0,mouth="smile",brow=0):
    e=look
    m={"smile":f'<path d="M-19 39Q0 45 19 39Q14 58 0 58Q-14 58 -19 39Z" fill="#fff" stroke="{O}" stroke-width="4" stroke-linejoin="round"/>',
       "talk":f'<path d="M-15 39Q0 35 15 39Q14 62 0 62Q-14 62 -15 39Z" fill="{O}"/><path d="M-9 56Q0 49 9 56Q6 61 0 61Q-6 61 -9 56Z" fill="{R}"/>',
       "hm":f'<path d="M-12 47Q2 41 14 46" fill="none" stroke="{O}" stroke-width="5" stroke-linecap="round"/>'}[mouth]
    return (sh("M40 -52C72 -50 82 -12 73 18C68 42 80 58 70 80C54 66 44 30 42 0Z",HA)   # hair tied back
      +ci(-55,2,11,SK)+ci(55,2,11,SK)
      +sh("M-54 -20C-54 -80 54 -80 54 -20V20C54 52 30 70 0 70C-30 70 -54 52 -54 20Z",SK)
      +f'<ellipse cx="-36" cy="18" rx="11" ry="7" fill="#EE9C83"/><ellipse cx="36" cy="18" rx="11" ry="7" fill="#EE9C83"/>'
      +sh("M-56 0C-66 -62 -38 -90 0 -90C38 -90 66 -62 56 0C53 -30 44 -52 28 -59C10 -66 -10 -66 -28 -59C-44 -52 -53 -30 -56 0Z",HA)   # swept back, high forehead
      +f'<path d="M-30 -66Q-24 -78 -12 -82M-8 -70Q-4 -79 4 -83M16 -69Q20 -76 24 -78M-47 -40Q-48 -56 -40 -66M47 -40Q48 -56 40 -66" fill="none" stroke="{BE}" stroke-width="4" stroke-linecap="round"/>'
      +sh("M-56 4C-58 30 -70 58 -66 90C-64 104 -56 110 -54 122L-42 124L-36 140L-22 140L-12 156L2 147L14 157L24 141L38 141L43 125L55 122C57 110 65 104 67 90C70 58 58 30 56 4C52 24 42 32 28 31C16 24 8 26 0 30C-8 26 -16 24 -28 31C-42 32 -52 24 -56 4Z",BE)   # long beard
      +f'<path d="M-46 58Q-50 80 -42 100M-28 76Q-30 98 -22 120M-6 84Q-6 110 -1 130M18 78Q22 100 16 120M36 66Q44 84 38 106M50 48Q56 62 54 78" fill="none" stroke="{HA}" stroke-width="4" stroke-linecap="round"/>'
      +m
      +sh("M0 27C-12 18 -27 23 -34 41C-20 44 -8 42 0 36C8 42 20 44 34 41C27 23 12 18 0 27Z","#CB7440",4)   # lighter moustache
      +f'<path d="M-3 2Q-11 17 2 18" fill="none" stroke="{O}" stroke-width="4" stroke-linecap="round"/>'
      +f'<g fill="#fff" fill-opacity=".45" stroke="{O}" stroke-width="7" stroke-linejoin="round"><path d="M-49 -22H-7L-9 4Q-10 11 -18 11H-38Q-45 11 -46 4Z"/><path d="M49 -22H7L9 4Q10 11 18 11H38Q45 11 46 4Z"/></g><path d="M-8 -14Q0 -19 8 -14M-48 -16L-57 -18M48 -16L57 -18" fill="none" stroke="{O}" stroke-width="7"/>'
      +f'<circle cx="{-27+e}" cy="-6" r="5" fill="{O}"/><circle cx="{27+e}" cy="-6" r="5" fill="{O}"/>'
      +f'<path d="M-42 {-34-brow}Q-28 {-42-brow} -13 {-35-brow}M13 -35Q28 -42 42 -34" fill="none" stroke="{HA}" stroke-width="7" stroke-linecap="round"/>')
BODY="M-108 210C-116 130 -110 98 -70 84C-44 76 -24 70 0 70C24 70 44 76 70 84C110 98 116 130 108 210Z"
def body(wear="shirt"):
    if wear=="stripes":
        s=f'<path d="{BODY}" fill="{C}"/><clipPath id="b"><path d="{BODY}"/></clipPath><g clip-path="url(#b)">'
        for k,x in enumerate(range(-120,130,20)): s+=f'<path d="M{x} 60Q{x-8} 130 {x+4} 220" fill="none" stroke="{["#E98BA0",T2,"#F08A3C",O][k%4]}" stroke-width="{[11,8,9,6][k%4]}"/>'
        return s+f'</g><path d="{BODY}" fill="none" stroke="{O}" stroke-width="6" stroke-linejoin="round"/>'+sh("M-34 68L-62 78L-50 108L-22 92Z",C,5)+sh("M34 68L62 78L50 108L22 92Z",C,5)
    if wear=="hoodie": return sh("M-72 88C-88 40 88 40 72 88Z",O,6)+sh(BODY,SH)+sh("M-74 86C-60 66 60 66 74 86C60 110 -60 110 -74 86Z","#5A4590",5)
    s=sh(BODY,SH)+sh("M-34 68L-60 78L-46 104L0 98L46 104L60 78L34 68Z",SH,5)
    if wear=="lanyard": s+=f'<path d="M-64 86L-5 162M64 86L5 162" stroke="{Y}" stroke-width="8" fill="none"/><rect x="-24" y="160" width="48" height="54" rx="5" fill="{C}" stroke="{O}" stroke-width="5"/><rect x="-24" y="160" width="48" height="16" fill="{R}" stroke="{O}" stroke-width="5"/><path d="M-12 187H12M-12 197H4" stroke="{O}" stroke-width="4" stroke-linecap="round"/>'
    return s

GL="#E8FBFA"
def save(name,s): open(f"assets/img/covers/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{s}</svg>')
def text(t,x,y,size,fill=O): return f'<text x="{x}" y="{y}" {F} font-size="{size}" fill="{fill}">{t}</text>'
def star(x,y,k,c=Y): return g(sh("M0 -40L11 -14L39 -12L17 6L25 34L0 18L-25 34L-17 6L-39 -12L-11 -14Z",c,6),x,y,0,k)
def rect(x,y,w,h,c,r=10,s=8): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{O}" stroke-width="{s}"/>'
def line(d,w=8,c=None): return f'<path d="{d}" fill="none" stroke="{c or O}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
ORB=("#F08A3C","#F49B55")

# Testing has three, as it's the biggest category
save("testing-1",burst(T,T2,360,190)+ln("M428 262L500 336",R,26,14)+f'<circle cx="350" cy="180" r="116" fill="{GL}" stroke="{O}" stroke-width="20"/>'+g(bug(R),350,184,12,2))
save("testing-2",burst(Y,Y2,360,190)+g(rect(-104,-140,208,290,C,14)+rect(-46,-160,92,40,R,10)+"".join(line(f"M-74 {y}l14 14l26 -30",11,T)+line(f"M-14 {y}H70",10) for y in(-72,-12,48))+rect(-76,90,38,34,"#fff",5,6)+line("M-14 108H40",10),360,204,-5)+g(bug(R),474,96,38,1.25))
save("testing-3",burst(P,P2,360,190)+g(packet(R,g(bug(T),0,4,0,1.1)),360,196,-6,1.22)+g(bug(Y),520,284,64,.9)+g(bug(T),196,110,-50,.8))
save("quality",burst(R,R2,360,190)+g(packet(Y,"",O)+star(0,2,1.15),360,192,5,1.24)+star(196,110,.7,C)+star(532,256,.85,C))
save("community",burst(T,T2,360,190)+sh("M170 84H410Q432 84 432 106V206Q432 228 410 228H270L214 274L222 228H170Q148 228 148 206V106Q148 84 170 84Z",C,9)+"".join(ci(x,156,13,R,6) for x in(236,290,344))+sh("M360 170H552Q572 170 572 190V276Q572 296 552 296H528L536 336L484 296H360Q340 296 340 276V190Q340 170 360 170Z",Y,9)+g(bug(R),456,236,90,1.05))
save("developers",burst(P,P2,360,190)+rect(196,62,328,216,O,18)+f'<rect x="216" y="82" width="288" height="176" rx="6" fill="{C}"/>'+line("M300 130L256 170L300 210M420 130L464 170L420 210",15,T)+line("M380 118L340 222",15,R)+sh("M168 284H552L580 322Q582 334 568 334H152Q138 334 140 322Z",Y,9))
save("tester-of-the-day",burst(R,R2,360,190)+sh("M300 220L266 344L316 322L344 360L372 226Z",T,8)+sh("M420 220L454 344L404 322L376 360L348 226Z",T,8)+"".join(g(f'<circle cx="0" cy="-104" r="27" fill="{Y}" stroke="{O}" stroke-width="8"/>',360,152,a) for a in range(0,360,30))+f'<circle cx="360" cy="152" r="104" fill="{Y}"/>'+ci(360,152,82,C,8)+star(360,154,1.5,R))
save("how-to",burst(*ORB,360,190)+g(rect(-150,-120,300,244,C,12)+f'<path d="M-146 -66H146" stroke="{R}" stroke-width="6"/>'+text("RECIPE",0,-82,30)+"".join(ci(-108,y,17,c,5)+text(n,-108,y+9,24,"#fff" if c!=Y else O)+line(f"M-70 {y}H{x}",10) for n,y,c,x in((1,-28,T,96),(2,26,R,60),(3,80,Y,84))),360,192,-4)+g(sh("M-12 -20H12V120Q0 134 -12 120Z",Y,7)+sh("M-32 -96Q-38 -20 0 -20Q38 -20 32 -96Q0 -116 -32 -96Z",GL,7),566,204,18,1.15))
save("automation",burst(T,T2,360,170)+line("M360 62V34",10)+ci(360,28,13,R,7)+rect(258,62,204,148,Y,30,9)+rect(284,92,152,66,O,20,0)+ci(326,125,17,GL,0)+ci(394,125,17,GL,0)+line("M326 184H394",10)+rect(232,112,26,48,R,8,7)+rect(462,112,26,48,R,8,7)+rect(290,214,140,90,C,12,9)+line("M290 240L214 262L204 226M430 240L506 262L516 226",30)+line("M290 240L214 262L204 226M430 240L506 262L516 226",14,Y)+g(packet(R,""),196,170,-8,.5)+g(packet(P,""),524,170,8,.5)+rect(-900,306,2520,40,P,20,9)+"".join(ci(x,326,9,C,5) for x in range(-894,1620,66)))
save("announcement",burst(Y,Y2,300,190)+g(sh("M-80 -38H-20L110 -108V108L-20 38H-80Q-104 38 -104 0Q-104 -38 -80 -38Z",R,10)+f'<path d="M-20 -38V38" stroke="{O}" stroke-width="9"/>'+sh("M-70 40H-24L-10 112H-56Z",T,9)+sh("M110 -116Q142 0 110 116Q78 0 110 -116Z",C,9),320,190,-8)+line("M484 112L540 84M502 172H566M484 234L540 264",14))
save("about",burst(Y,Y2,360,170)+g(body("stripes")+ben(0,"smile"),360,166,0,1.35))
save("conferences",burst(P,P2,360,0)+line("M212 -91L340 116M508 -91L380 116",24)+line("M212 -91L340 116M508 -91L380 116",12,Y)+rect(246,112,228,226,C,18,10)+f'<path d="M250 130Q250 116 264 116H456Q470 116 470 130V180H250Z" fill="{R}"/><path d="M250 180H470" stroke="{O}" stroke-width="8"/>'+text("SPEAKER",360,162,32,"#fff")+g(bug(T),360,262,0,1.4))
# Round badge for the sidebar and the browser tab
face=burst(T,T2,120,110)+g(body("stripes")+ben(),120,112,0,1.02)
open("assets/img/avatar.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><clipPath id="r"><circle cx="120" cy="120" r="114"/></clipPath><g clip-path="url(#r)">{face}</g><circle cx="120" cy="120" r="114" fill="none" stroke="{O}" stroke-width="9"/></svg>')
