#!/usr/bin/env python3
"""Localized Nordic-blue site screenshots with real TMDB posters.
Posters: TMDB image CDN. Commercial use needs TMDB licence (see README/PR);
attribution + legal footnote are rendered by tools/build.py on every page."""
import json, os, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

POSTERS = """1E5baAaEse26fej7uHcjOgEE2t2 d5NXSklXo0qyIYkgV94XAgMIckC q6y0Go1tsGEsmtFryDOJo3dEmqu
arw2vcBveWOVZr6pxd9XTd1TdQa 9gk7adHYeDvHkCSEqAvQNLV5Uge pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK
f89U3ADr1oiB1s9GkdPOEpXUk5H xBHvZcjRiWyobQ9kxBhO6B2dtRI gEU2QniE6E77NI6lCU6MxlNBvIx
qJ2tW6WMUDux911r6m7haRef0WH d5iIlFn5s0ImszYzBPb8JPIfbXD 6oom5QYQ2yQTMJIbnvbkBL9cHo6
RYMX2wcKCBAr24UyPD7xwmjaTn udDclJoHjfjb8Ekgsd4FDteOkCU 7IiTTgloJzvGI1TAYymCfbfl3vT
39wmItIWsg5sZMyRUHLkWBcuVCM""".split()
BG, CARD, LINE, INK, MUTE, ACC = (13,22,32),(22,40,58),(36,64,92),(242,247,251),(168,191,210),(77,201,232)
FONTS = {"he":"/usr/share/fonts/truetype/noto/NotoSansHebrew-Bold.ttf",
 "ar":"/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
 "ja":"/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
 "zh-Hant":"/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"}
def font(lang,size,bold=True):
    p=FONTS.get(lang,"/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf")
    if not os.path.exists(p): p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p,size)
def posters():
    os.makedirs("assets/art/tmdb",exist_ok=True); out=[]
    for p in POSTERS:
        f=f"assets/art/tmdb/{p}.jpg"
        if not os.path.exists(f):
            urllib.request.urlretrieve(f"https://image.tmdb.org/t/p/w500/{p}.jpg",f)
        out.append(Image.open(f).convert("RGB"))
    return out
def rr(d,box,r,fill=None,outline=None,w=1): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def text(d,xy,s,lang,size=30,fill=INK,anchor="la",bold=True):
    s=s.replace("▶ ","").replace("★ ","")
    if lang in ("he","ar") and anchor=="la":
        d.text((554,xy[1]),s[:80],font=font(lang,size,bold),fill=fill,anchor="ra",direction="rtl")
    else:
        d.text(xy,s[:80],font=font(lang,size,bold),fill=fill,anchor=anchor)
def paste_cover(im,box,src):
    x,y,x2,y2=box; w,h=x2-x,y2-y; s=max(w/src.width,h/src.height)
    r=src.resize((int(src.width*s+1),int(src.height*s+1)))
    im.paste(r.crop(((r.width-w)//2,(r.height-h)//2,(r.width-w)//2+w,(r.height-h)//2+h)),(x,y))
def base(lang,title):
    im=Image.new("RGB",(590,1278),BG); d=ImageDraw.Draw(im)
    text(d,(36,42),"▶ Zapfy",lang,34,ACC); text(d,(36,104),title,lang,38)
    return im,d
def grid(lang,title,ps,off=0):
    im,d=base(lang,title)
    for i in range(9):
        x=36+(i%3)*178; y=180+(i//3)*330
        paste_cover(im,(x,y,x+158,y+237),ps[(i+off)%len(ps)])
        rr(d,(x,y+248,x+120,y+272),12,(18,52,74)); text(d,(x+12,y+250),"★ 8."+str(i),lang,20,ACC)
    return im
def detail(lang,labels,ps):
    im=Image.new("RGB",(590,1278),BG); d=ImageDraw.Draw(im)
    paste_cover(im,(0,0,590,620),ps[3]); im.paste(Image.new("RGB",(590,180),BG),(0,520))
    # soft fade approximation
    for y in range(440,620):
        a=int(255*(y-440)/180); d.line([(0,y),(590,y)],fill=tuple(int(BG[i]*a/255+im.getpixel((10,y))[i]*(255-a)/255) for i in range(3)))
    text(d,(36,650),"Dune",lang,52); text(d,(36,722),"2021 · ★ 8.0 · Sci-Fi",lang,26,MUTE,bold=False)
    rr(d,(36,790,554,866),18,ACC); text(d,(295,808),"▶ "+labels["play"],lang,30,(6,32,46),anchor="ma")
    for i in range(4):
        x=36+i*136; paste_cover(im,(x,930,x+116,1104),ps[(i+5)%len(ps)])
    text(d,(36,1140),labels["continue"],lang,28)
    return im
def guide(lang,labels,w=590,h=1278):
    im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im)
    text(d,(36,42),"▶ Zapfy",lang,34,ACC); text(d,(36,104),labels["shot_guide"],lang,40)
    chans=["Nova 1","Nova 2","Arena Sport","Polar 24","Filmkanalen","Barnkanalen","Nyheter 24","Sport Extra"]
    rows=8 if h>900 else 6
    for i in range(rows):
        y=190+i*((h-260)//rows); rr(d,(36,y,w-36,y+92),16,CARD,LINE,2)
        rr(d,(56,y+18,112,y+74),12,ACC); text(d,(84,y+28),str(i+1),lang,28,(6,32,46),anchor="ma")
        text(d,(132,y+16),chans[i],lang,28); text(d,(132,y+52),"19:00 – 20:00",lang,22,MUTE,bold=False)
        rr(d,(w-260,y+28,w-60,y+44),8,(35,80,110)); rr(d,(w-260,y+28,w-260+int(200*(.25+i*.08)),y+44),8,ACC)
    return im
LABELS={"sv":{"shot_home":"Topp 10 filmer denna vecka","shot_guide":"Tv-guide","shot_series":"Serier","shot_films":"Filmer","continue":"Fortsätt titta","play":"Spela","search":"Sök","favourites":"Favoriter"},
"en":{"shot_home":"Top 10 films this week","shot_guide":"TV guide","shot_series":"Series","shot_films":"Films","continue":"Continue watching","play":"Play","search":"Search","favourites":"Favourites"}}
def main():
    ps=posters(); i18n=json.load(open("tools/i18n.json")); labels=dict(LABELS)
    for k,v in i18n.items(): labels[k]={x:v.get(x,LABELS["en"][x]) for x in LABELS["en"]}
    for lang,lab in labels.items():
        os.makedirs(f"assets/shots/{lang}",exist_ok=True)
        imgs={"home":grid(lang,lab["shot_home"],ps,0),"guide":guide(lang,lab),
              "series":detail(lang,lab,ps),"films":grid(lang,lab["shot_films"],ps,6),
              "offline":grid(lang,lab["continue"],ps,9),"saved":grid(lang,lab["favourites"],ps,12),
              "tablet_guide":guide(lang,lab,1600,1000)}
        for name,im in imgs.items(): im.save(f"assets/shots/{lang}/{name}.webp",quality=82,method=6)
    # preview contact sheet: sv/en/fr/ja/he/ar heroes
    sheet=Image.new("RGB",(1180,1278),(8,16,24))
    for i,lang in enumerate(["sv","en","fr","ja","he","ar"]):
        im=Image.open(f"assets/shots/{lang}/home.webp").resize((295,639))
        sheet.paste(im,((i%4)*295,(i//4)*639))
    sheet.save("/tmp/zapfy-site-preview.jpg",quality=88)
    print("images",len(labels),"languages")
if __name__=="__main__": main()
