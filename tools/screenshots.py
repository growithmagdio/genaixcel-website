import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist"])
        for name,vp in [('d',{'width':1440,'height':900}),('m',{'width':390,'height':844})]:
            pg=await b.new_page(viewport=vp)
            errs=[];pg.on('console',lambda m:errs.append(m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append('PAGEERR '+str(e)))
            await pg.goto('http://localhost:8765/',wait_until='networkidle');await pg.wait_for_timeout(2500)
            H=await pg.evaluate('document.body.scrollHeight')
            film=await pg.evaluate("document.querySelector('#top').offsetHeight")
            spots={'hero0':0,'hero1':int(film*.25),'hero2':int(film*.45),'hero3':int(film*.75)}
            for sel in ['#about','#build','#services','#workflow','#gallery','#tools','#contact']:
                y=await pg.evaluate(f"document.querySelector('{sel}').offsetTop")
                spots[sel[1:]]=y
            bt=await pg.evaluate("[document.querySelector('#build').offsetTop,document.querySelector('#build').offsetHeight]")
            spots['build-fold']=bt[0]+int((bt[1]-vp['height'])*.4); spots['build-spin']=bt[0]+int((bt[1]-vp['height'])*.85)
            wf=await pg.evaluate("[document.querySelector('#workflow').offsetTop,document.querySelector('#workflow').offsetHeight]")
            spots['workflow-mid']=wf[0]+int((wf[1]-vp['height'])*.6)
            for k,y in spots.items():
                await pg.evaluate(f'window.scrollTo(0,{y})');await pg.wait_for_timeout(1400)
                await pg.screenshot(path=f'/tmp/shots/{name}-{k}.png')
            print(name,'height',H,'errors',errs[:8])
        await b.close()
asyncio.run(main())
