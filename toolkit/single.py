# Alternative single-image layouts (1080x1350) so weeks don't repeat build.py's list card.
# Usage: python3 single.py file.json   (replace TOOLKIT_DIR first, as with build.py)
# Layouts: "photo" (full-bleed Unsplash photo graded warm and dark on the top half, DM bubble sticker, headline + body below; see week6.json), "define" (dictionary entry: headword, pronunciation, numbered definitions, headline; see week5.json), "mockup" (headline + laptop mockup with an overlapping second screen and a palette row, for project or concept spotlights, see week4.json), "date" (big framed date + headline), "dm" (headline + DM chat mockup lead driver), "report" (headline + website check report card, see week3.json)
import json, sys, asyncio, re
from playwright.async_api import async_playwright
D='TOOLKIT_DIR'
MARK=re.search(r"MARK = '''(.*?)'''",open(D+'/build.py').read(),re.S).group(1)
CSS='''@font-face{font-family:'Cormorant';src:url(cormorant-garamond-latin-500-italic.woff2);font-style:italic;font-weight:500}
@font-face{font-family:'Josefin';src:url(josefin-sans-latin-300-normal.woff2);font-weight:300}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#0d0a09;color:#f5f0ea;font-family:'DM Sans';position:relative;overflow:hidden}
.glow{position:absolute;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,rgba(207,100,41,.22),rgba(0,0,0,0) 62%)}
.wrap{position:absolute;inset:96px;display:flex;flex-direction:column}
.top{display:flex;align-items:center;justify-content:space-between}
.brand{display:flex;align-items:center;gap:24px}.brand svg{width:56px;height:56px}
.word{font-family:'Josefin';font-weight:300;letter-spacing:8px;font-size:28px;color:#fff}.word span{color:#d4a070}
.tag{font-family:'Josefin';font-weight:300;letter-spacing:7px;font-size:24px;text-transform:uppercase;color:#f0a46e}
h1{font-weight:500;font-size:96px;line-height:1.02;letter-spacing:-3.5px}
h1 em{font-family:'Cormorant';font-style:italic;font-weight:500;color:#d4a070;font-size:1.1em;letter-spacing:-1px}
.body{font-weight:300;font-size:34px;line-height:1.45;color:#9a8a82}
.foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between}
.btn{display:flex;align-items:center;gap:22px;background:linear-gradient(#ee8a4c,#cf6429);border-radius:999px;padding:14px 14px 14px 40px;font-size:30px;font-weight:500;color:#0d0a09;box-shadow:0 18px 50px rgba(207,100,41,.35)}
.chip{width:58px;height:58px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}
.url{font-family:'Josefin';letter-spacing:5px;font-size:24px;color:#9a8a82}
/* date layout */
.dwrap{margin-top:100px;display:flex;gap:56px;align-items:center}
.frame{position:relative;width:340px;height:340px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center}
.frame i{position:absolute;width:54px;height:54px;border-color:#cf6429;border-style:solid;border-width:0}
.frame .a{left:0;top:0;border-left-width:3px;border-top-width:3px}.frame .b{right:0;top:0;border-right-width:3px;border-top-width:3px}
.frame .c{left:0;bottom:0;border-left-width:3px;border-bottom-width:3px}.frame .d{right:0;bottom:0;border-right-width:3px;border-bottom-width:3px}
.dn{font-family:'Cormorant';font-style:italic;font-weight:500;font-size:190px;line-height:.85;color:#d4a070}
.dm{font-family:'Josefin';letter-spacing:8px;font-size:24px;color:#f0a46e;text-transform:uppercase;margin-top:34px}
.dside .tag{margin-bottom:18px}.dside .big{font-size:44px;font-weight:300;line-height:1.25;color:#f5f0ea}
.dh{margin-top:96px}
.dbody{margin-top:40px;max-width:860px}
/* dm layout */
.phone{margin-top:64px;background:#141010;border:1px solid #2a2018;border-radius:28px;padding:40px 44px;display:flex;flex-direction:column;gap:26px}
.ph{display:flex;align-items:center;gap:20px;padding-bottom:26px;border-bottom:1px solid #2a2018}
.av{width:64px;height:64px;border-radius:50%;background:#0d0a09;border:1px solid #2a2018;display:flex;align-items:center;justify-content:center}.av svg{width:38px;height:38px}
.pn{font-size:28px;font-weight:500}.ps{font-size:22px;font-weight:300;color:#9a8a82;margin-top:2px}
.me{align-self:flex-end;background:linear-gradient(#ee8a4c,#cf6429);color:#0d0a09;border-radius:30px 30px 8px 30px;padding:20px 36px;font-size:40px;font-weight:500;letter-spacing:4px}
.them{align-self:flex-start;max-width:720px;background:#1c1614;border:1px solid #2a2018;border-radius:30px 30px 30px 8px;padding:24px 32px;font-size:29px;font-weight:300;line-height:1.4;color:#f5f0ea}
.them b{font-weight:500;color:#d4a070}
/* report layout */
.rep{margin-top:52px;background:#141010;border:1px solid #2a2018;border-radius:28px;padding:34px 44px 18px}
.rh{display:flex;justify-content:space-between;align-items:center;padding-bottom:24px;border-bottom:1px solid #2a2018}
.rh .t{font-family:'Josefin';letter-spacing:6px;font-size:22px;color:#9a8a82;text-transform:uppercase}
.rh .s{font-size:24px;color:#5a4a42}
.row{display:flex;align-items:center;gap:28px;padding:20px 0;border-bottom:1px solid #1f1814}
.row:last-child{border-bottom:0}
.ring{width:50px;height:50px;flex:none;border-radius:50%;border:2px solid #cf6429;display:flex;align-items:center;justify-content:center;color:#d4a070;font-size:26px}
.rl{font-size:34px;font-weight:500;width:200px;flex:none}
.rd{font-size:27px;font-weight:300;color:#9a8a82;line-height:1.3}
.row.hi .rl{color:#d4a070}.row.hi .ring{background:linear-gradient(#ee8a4c,#cf6429);color:#0d0a09;border-color:transparent}
/* mockup layout */
.mk{position:relative;margin-top:50px;height:520px}
.lap{position:absolute;left:10px;top:0;width:780px}
.lap .scr{background:#1c1614;border:1px solid #2a2018;border-radius:22px 22px 0 0;padding:16px 16px 0}
.lap .scr img{display:block;width:100%;height:410px;object-fit:cover;object-position:top center;border-radius:8px 8px 0 0}
.lap .base{height:26px;margin:0 -50px;background:linear-gradient(#2a2018,#141010);border-radius:0 0 26px 26px;box-shadow:0 30px 70px rgba(0,0,0,.6)}
.lap .base:after{content:'';display:block;width:150px;height:8px;margin:0 auto;background:#0d0a09;border-radius:0 0 8px 8px}
.sec{position:absolute;right:0;top:180px;width:380px;border-radius:20px;overflow:hidden;border:1px solid #2a2018;box-shadow:0 30px 80px rgba(0,0,0,.7);background:#141010}
.sec .sb{height:34px;background:#1c1614;display:flex;align-items:center;gap:9px;padding:0 16px}.sec .sb i{width:10px;height:10px;border-radius:50%;background:#3a2e28}
.sec img{display:block;width:100%;height:270px;object-fit:cover;object-position:top center}
.pal{margin-top:40px;margin-bottom:56px;display:flex;align-items:center;gap:18px}
.pal .k{font-family:'Josefin';letter-spacing:6px;font-size:20px;color:#9a8a82;text-transform:uppercase;margin-right:10px}
.pal b{width:44px;height:44px;border-radius:50%;border:1px solid #2a2018;display:block}
/* photo layout (graded stock photo top, headline below) */
.ph0{position:absolute;left:0;top:0;width:1080px;height:800px;overflow:hidden}
.ph0 img{width:100%;height:100%;object-fit:cover;filter:grayscale(.55) sepia(.55) saturate(1.3) brightness(.62) contrast(1.08)}
.ph0:after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,10,9,.72) 0%,rgba(13,10,9,.05) 26%,rgba(207,100,41,.10) 55%,rgba(13,10,9,1) 100%)}
.bub{position:absolute;right:0;top:290px;display:flex;flex-direction:column;align-items:flex-end;gap:14px;z-index:2}
.bub .m{background:linear-gradient(#ee8a4c,#cf6429);color:#0d0a09;border-radius:34px 34px 8px 34px;padding:22px 38px;font-size:40px;font-weight:500;letter-spacing:2px;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.bub .m2{background:#1c1614;border:1px solid #3a2e28;color:#f5f0ea;border-radius:34px 34px 34px 8px;padding:20px 32px;font-size:28px;font-weight:300;align-self:flex-start;box-shadow:0 20px 60px rgba(0,0,0,.5)}
.bub .s{font-family:'Josefin';letter-spacing:4px;font-size:18px;color:#cfc4ba;text-transform:uppercase}
.wrap .ptxt{margin-top:auto;margin-bottom:56px}
.wrap.pw{position:absolute}
/* define layout (dictionary entry, for word-of-the-year or definition posts) */
.dict{margin-top:84px}
.hw{font-family:'Cormorant';font-style:italic;font-weight:500;font-size:230px;line-height:.9;color:#d4a070;letter-spacing:-4px}
.pr{margin-top:26px;font-family:'Josefin';letter-spacing:6px;font-size:26px;color:#9a8a82}
.pr b{font-weight:300;color:#f0a46e;margin-left:24px}
.defs{margin-top:44px;padding-top:40px;border-top:1px solid #2a2018;display:flex;flex-direction:column;gap:26px}
.df{display:flex;gap:28px;font-size:36px;font-weight:300;line-height:1.35;color:#cfc4ba}
.df i{font-style:normal;font-family:'Cormorant';font-style:italic;color:#d4a070;font-size:42px;line-height:1.1;flex:none;width:34px}
.df.hi{color:#f5f0ea}
.dlh{margin-top:auto;margin-bottom:56px}
'''
def top(right=''):
    return f'<div class="top"><div class="brand">{MARK}<div class="word">NEXT<span>BYT</span></div></div>{right}</div>'
def foot(cta):
    return f'<div class="foot"><div class="btn">{cta}<div class="chip">&rarr;</div></div><div class="url">NEXTBYT.UK</div></div>'
def page(p):
    if p['layout']=='date':
        glow='<div class="glow" style="left:-420px;top:-380px"></div>'
        mid=f'''<div class="dwrap"><div class="frame"><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i><div class="dn">{p["day"]}</div><div class="dm">{p["month"]}</div></div>
<div class="dside"><div class="tag">{p["tag"]}</div><div class="big">{p["side"]}</div></div></div>
<h1 class="dh">{p["h1"]}</h1><div class="body dbody">{p["body"]}</div>'''
    elif p['layout']=='photo':
        glow='<div class="ph0"><img src="'+p['img']+'" style="object-position:'+p.get('pos','center')+'"></div><div class="glow" style="right:-560px;bottom:-640px"></div>'
        b=p.get('bubbles',[])
        bub=('<div class="bub">'+''.join('<div class="'+c+'">'+t+'</div>' for c,t in b)+'</div>') if b else ''
        mid=bub+'<div class="ptxt"><div class="tag">'+p['tag']+'</div><h1 style="margin-top:24px;'+p.get('h1style','')+'">'+p['h1']+'</h1><div class="body" style="margin-top:30px;max-width:860px">'+p['body']+'</div></div>'
        f=foot(p['cta']).replace('class="foot"','class="foot" style="margin-top:0"')
        return '<html><head><style>'+CSS+'</style></head><body>'+glow+'<div class="wrap">'+top()+mid+f+'</div></body></html>'
    elif p['layout']=='define':
        glow='<div class="glow" style="left:-520px;top:-300px"></div>'
        defs=''.join(f'<div class="df{" hi" if d[0]=="hi" else ""}"><i>{i}.</i><div>{d[1]}</div></div>' for i,d in enumerate(p['defs'],1))
        mid=f'''<div class="dict"><div class="tag">{p["tag"]}</div><div class="hw" style="margin-top:40px">{p["word"]}</div><div class="pr">{p["pron"]}<b>{p["pos"]}</b></div>
<div class="defs">{defs}</div></div><h1 class="dlh" style="font-size:84px">{p["h1"]}</h1>'''
    elif p['layout']=='mockup':
        glow='<div class="glow" style="right:-480px;top:-420px"></div>'
        sw=''.join(f'<b style="background:{c}"></b>' for c in p['palette'])
        mid=f'''<div class="tag" style="margin-top:50px">{p["tag"]}</div><h1 style="margin-top:22px;{p.get("h1style","")}">{p["h1"]}</h1>
<div class="mk"><div class="lap"><div class="scr"><img src="{p["img"]}"></div><div class="base"></div></div><div class="sec"><div class="sb"><i></i><i></i><i></i></div><img src="{p["img2"]}"></div></div>
<div class="pal"><div class="k">{p.get("palabel","Palette")}</div>{sw}</div>'''
    elif p['layout']=='report':
        glow='<div class="glow" style="left:-460px;bottom:-520px"></div>'
        rows=''.join(f'<div class="row{" hi" if r[0]=="hi" else ""}"><div class="ring">{"&rarr;" if r[0]=="hi" else "&#10003;"}</div><div class="rl">{r[1]}</div><div class="rd">{r[2]}</div></div>' for r in p['rows'])
        mid=f'''<div class="tag" style="margin-top:64px">{p["tag"]}</div><h1 style="margin-top:24px;{p.get("h1style","")}">{p["h1"]}</h1>
<div class="rep"><div class="rh"><div class="t">{p["rtitle"]}</div><div class="s">{p["rsub"]}</div></div>{rows}</div>'''
    else:
        glow='<div class="glow" style="right:-420px;bottom:-420px"></div>'
        msgs=''.join(f'<div class="{w}">{t}</div>' for w,t in p['chat'])
        mid=f'''<div class="tag" style="margin-top:72px">{p["tag"]}</div><h1 style="margin-top:24px">{p["h1"]}</h1>
<div class="phone"><div class="ph"><div class="av">{MARK}</div><div><div class="pn">nextbyt_web</div><div class="ps">Direct message</div></div></div>{msgs}</div>'''
    return f'<html><head><style>{CSS}</style></head><body>{glow}<div class="wrap">{top()}{mid}{foot(p["cta"])}</div></body></html>'
async def main(spec):
    posts=json.load(open(spec))
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=await b.new_page(viewport={'width':1080,'height':1350})
        for p in posts:
            h=f"{D}/{p['slug']}.html"; open(h,'w').write(page(p))
            await pg.goto('file://'+h); await pg.wait_for_timeout(400); await pg.screenshot(path=f"{D}/{p['slug']}.png"); print('ok',p['slug'])
        await b.close()
asyncio.run(main(sys.argv[1]))
