#!/usr/bin/env python3
"""Localized Nordic-blue site screenshots with own generated example posters.
Own posters drawn here (invented titles per language) mixed with public-domain
classic posters from Wikimedia Commons, see POSTER-LICENCES.md. Legal footnote rendered by tools/build.py."""
import json, os, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BG, CARD, LINE, INK, MUTE, ACC = (13,22,32),(22,40,58),(36,64,92),(242,247,251),(168,191,210),(77,201,232)
FONTS = {"he":"/usr/share/fonts/truetype/noto/NotoSansHebrew-Bold.ttf",
 "ar":"/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
 "ja":"/tmp/NotoSansCJK-Regular.ttc",
 "zh-Hant":"/tmp/NotoSansCJK-Regular.ttc"}
def font(lang,size,bold=True):
    p=FONTS.get(lang,"/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf")
    if not os.path.exists(p):
        for alt in ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
            if os.path.exists(alt): p=alt; break
    return ImageFont.truetype(p,size)

TITLES={
"sv":["Norrsken över fjorden","Den sista fyren","Isblå horisont","Staden som sov","Vintervägen","Djupet kallar","Midnattssol","Det tysta berget","Storm över havet","Hemkomsten","Nordens hjärta","Skuggan i snön"],
"en":["Northern Lights","The Last Lighthouse","Ice Blue Horizon","The Sleeping City","Winter Road","The Deep Calls","Midnight Sun","The Silent Mountain","Storm over the Sea","Coming Home","Heart of the North","Shadow in the Snow"],
"fr":["Aurores du nord","Le dernier phare","Horizon bleu glace","La ville endormie","Route d'hiver","L'appel des profondeurs","Soleil de minuit","La montagne silencieuse","Tempête sur la mer","Le retour","Cœur du Nord","Ombre dans la neige"],
"it":["Aurora boreale","L'ultimo faro","Orizzonte azzurro","La città addormentata","Strada d'inverno","Il richiamo del profondo","Sole di mezzanotte","La montagna silenziosa","Tempesta sul mare","Il ritorno a casa","Cuore del Nord","Ombra nella neve"],
"he":["אורות הצפון","המגדלור האחרון","אופק כחול קרח","העיר הישנה","דרך החורף","קריאת המעמקים","שמש חצות","ההר השקט","סערה מעל הים","השיבה הביתה","לב הצפון","צל בשלג"],
"ja":["北のオーロラ","最後の灯台","氷の青い水平線","眠る街","冬の道","深海の呼び声","真夜中の太陽","静かな山","海の嵐","帰郷","北の心","雪の影"],
"ro":["Aurora nordului","Ultimul far","Orizont albastru","Orașul adormit","Drumul iernii","Chemarea adâncului","Soarele de la miezul nopții","Muntele tăcut","Furtună pe mare","Întoarcerea acasă","Inima nordului","Umbra în zăpadă"],
"zh-Hant":["北極光","最後的燈塔","冰藍地平線","沉睡的城市","冬日之路","深海的呼喚","午夜太陽","寂靜的山","海上風暴","回家之路","北方之心","雪中之影"],
"is":["Norðurljós","Síðasti vitinn","Ísblár sjóndeildarhringur","Sofandi borgin","Vetrarvegurinn","Kall djúpsins","Miðnætursól","Þögla fjallið","Stormur á hafi","Heimkoman","Hjarta norðursins","Skuggi í snjó"],
"id":["Cahaya Utara","Mercusuar Terakhir","Cakrawala Biru Es","Kota yang Tertidur","Jalan Musim Dingin","Panggilan Kedalaman","Matahari Tengah Malam","Gunung yang Sunyi","Badai di Laut","Pulang ke Rumah","Jantung Utara","Bayangan di Salju"],
"ar":["أضواء الشمال","المنارة الأخيرة","أفق أزرق جليدي","المدينة النائمة","طريق الشتاء","نداء الأعماق","شمس منتصف الليل","الجبل الصامت","عاصفة فوق البحر","العودة إلى الوطن","قلب الشمال","ظل في الثلج"],
"vi":["Ánh sáng phương Bắc","Ngọn hải đăng cuối cùng","Chân trời xanh băng","Thành phố ngủ yên","Con đường mùa đông","Tiếng gọi vực sâu","Mặt trời nửa đêm","Ngọn núi lặng im","Bão trên biển","Trở về nhà","Trái tim phương Bắc","Bóng trong tuyết"],
"de":["Nordlichter","Der letzte Leuchtturm","Eisblauer Horizont","Die schlafende Stadt","Winterstraße","Der Ruf der Tiefe","Mitternachtssonne","Der stille Berg","Sturm über dem Meer","Heimkehr","Herz des Nordens","Schatten im Schnee"],
"pt":["Luzes do Norte","O Último Farol","Horizonte Azul Gelo","A Cidade Adormecida","Estrada de Inverno","O Chamado das Profundezas","Sol da Meia-Noite","A Montanha Silenciosa","Tempestade no Mar","Regresso a Casa","Coração do Norte","Sombra na Neve"],
"cs":["Polární záře","Poslední maják","Ledově modrý obzor","Spící město","Zimní cesta","Volání hlubin","Půlnoční slunce","Tichá hora","Bouře nad mořem","Návrat domů","Srdce severu","Stín ve sněhu"]}
PALETTES=[((10,42,74),(77,201,232)),((8,32,58),(64,170,220)),((13,54,84),(140,220,245)),((16,38,72),(90,190,230)),((9,48,66),(70,210,200)),((20,44,86),(120,200,240))]
def wrap(d,title,lang,maxw,size):
    words=title.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font(lang,size))<=maxw or not cur: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines[:3]
def make_poster(lang,title,i,w=400,h=600):
    top,acc=PALETTES[i%len(PALETTES)]
    im=Image.new("RGB",(w,h),top); d=ImageDraw.Draw(im,"RGBA")
    for y in range(h):
        f=y/h; d.line([(0,y),(w,y)],fill=tuple(int(top[c]*(1-f)+8*f) for c in range(3)))
    m=i%6
    if m==0: # aurora bands + stars
        for k in range(4):
            pts=[(x,90+k*46+int(38*__import__("math").sin(x/70+k))) for x in range(0,w+1,20)]
            d.line(pts,fill=acc+(120-k*22,),width=26)
        for k in range(40): d.ellipse([k*97%w,k*61%300,k*97%w+3,k*61%300+3],fill=(255,255,255,180))
    elif m==1: # lighthouse beam
        d.polygon([(w//2,300),(w,180),(w,330)],fill=acc+(70,))
        d.rectangle([w//2-26,300,w//2+26,520],fill=(18,52,80)); d.rectangle([w//2-26,350,w//2+26,385],fill=acc)
        d.ellipse([w//2-20,268,w//2+20,308],fill=(255,244,200))
    elif m==2: # mountains + moon
        d.ellipse([w-150,60,w-60,150],fill=(240,248,255))
        d.polygon([(0,520),(140,300),(280,520)],fill=(14,58,88)); d.polygon([(120,520),(280,260),(w,520)],fill=(10,44,72))
        d.polygon([(248,306),(280,260),(312,306),(292,292),(280,306),(266,292)],fill=(235,246,252))
    elif m==3: # city skyline
        for k in range(7):
            x=k*60-10; bh=180+(k*73)%190; d.rectangle([x,520-bh,x+52,520],fill=(12,40,66))
            for wy in range(520-bh+16,500,34):
                for wx in range(x+8,x+44,16):
                    if (wx+wy)%3: d.rectangle([wx,wy,wx+7,wy+10],fill=acc+(200,))
        d.ellipse([50,60,130,140],fill=(240,248,255))
    elif m==4: # waves
        for k in range(6):
            pts=[(x,300+k*38+int(20*__import__("math").sin(x/55+k*1.3))) for x in range(0,w+1,16)]
            d.line(pts,fill=acc+(190-k*26,),width=10)
        d.ellipse([w//2-55,90,w//2+55,200],fill=acc)
    else: # forest + sun
        d.ellipse([w//2-60,80,w//2+60,200],fill=(255,240,205))
        for k in range(6):
            x=20+k*66; d.polygon([(x,520),(x+30,300+(k%3)*50),(x+60,520)],fill=(10,50,70))
    d.rectangle([0,h-150,w,h],fill=(6,20,34,215))
    size=34
    lines=wrap(d,title,lang,w-44,size)
    while len(lines)>2 and size>22:
        size-=4; lines=wrap(d,title,lang,w-44,size)
    y=h-138
    for ln in lines:
        if lang in ("he","ar"): d.text((w-22,y),ln,font=font(lang,size),fill=INK,anchor="ra",direction="rtl")
        else: d.text((22,y),ln,font=font(lang,size),fill=INK)
        y+=size+8
    d.rectangle([22,h-34,86,h-28],fill=acc)
    return im
CLASSICS=["voyage-lune.jpg","the-kid.jpg","safety-last.jpg","the-general.jpg","metropolis.jpg","steamboat-bill.jpg"]
def classic(i,w=400,h=600):
    src=Image.open(f"assets/art/classics/{CLASSICS[i%len(CLASSICS)]}").convert("RGB")
    im=Image.new("RGB",(w,h),BG); paste_cover(im,(0,0,w,h),src); return im
def posters(lang):
    own=[make_poster(lang,t,i) for i,t in enumerate(TITLES.get(lang,TITLES["en"]))]
    # mix: classic, own, classic, own ... (6 classics + 6 own)
    return [classic(i//2) if i%2==0 else own[i] for i in range(12)]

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
    text(d,(36,650),TITLES.get(lang,TITLES["en"])[3],lang,44); text(d,(36,722),"2021 · ★ 8.0 · Sci-Fi",lang,26,MUTE,bold=False)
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
    i18n=json.load(open("tools/i18n.json")); labels=dict(LABELS)
    for k,v in i18n.items(): labels[k]={x:v.get(x,LABELS["en"][x]) for x in LABELS["en"]}
    for lang,lab in labels.items():
        ps=posters(lang)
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
    os.makedirs("assets/art/example",exist_ok=True)
    for i,im in enumerate(posters("en")): im.save(f"assets/art/example/poster-{i+1:02d}.jpg",quality=86)
    sheet.save("/tmp/zapfy-site-preview.jpg",quality=88)
    print("images",len(labels),"languages")
if __name__=="__main__": main()
