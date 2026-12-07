import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist"])
        ctx=await b.new_context(viewport={'width':1280,'height':720},record_video_dir='/tmp/rec',record_video_size={'width':1280,'height':720})
        pg=await ctx.new_page()
        await pg.goto('http://localhost:8765/',wait_until='networkidle');await pg.wait_for_timeout(2500)
        H=await pg.evaluate('document.body.scrollHeight-innerHeight')
        film=await pg.evaluate("document.querySelector('#top').offsetHeight")
        y=0
        async def glide(to,ms):
            nonlocal y
            steps=max(1,ms//33)
            for i in range(1,steps+1):
                await pg.evaluate(f'window.scrollTo(0,{int(y+(to-y)*i/steps)})');await pg.wait_for_timeout(33)
            y=to
        await glide(film-720,9000); await pg.wait_for_timeout(800)
        for sel,ms,hold in [('#about',2500,1500),('#build',1500,300)]:
            t=await pg.evaluate(f"document.querySelector('{sel}').offsetTop");await glide(t,ms);await pg.wait_for_timeout(hold)
        bt=await pg.evaluate("[document.querySelector('#build').offsetTop,document.querySelector('#build').offsetHeight]")
        await glide(bt[0]+bt[1]-720,7000);await pg.wait_for_timeout(600)
        t=await pg.evaluate("document.querySelector('#services').offsetTop");await glide(t,1800);await pg.wait_for_timeout(1200)
        await glide(t+500,1500);await pg.wait_for_timeout(600)
        wf=await pg.evaluate("[document.querySelector('#workflow').offsetTop,document.querySelector('#workflow').offsetHeight]")
        await glide(wf[0],1500);await glide(wf[0]+wf[1]-720,5500);await pg.wait_for_timeout(500)
        t=await pg.evaluate("document.querySelector('#ringwrap').getBoundingClientRect().top+scrollY-170");await glide(int(t),2000);await pg.wait_for_timeout(3500)
        await pg.click('#gNext');await pg.wait_for_timeout(900);await pg.click('#gNext');await pg.wait_for_timeout(1200)
        t=await pg.evaluate("document.querySelector('#tools').offsetTop");await glide(t+60,2000);await pg.wait_for_timeout(1500)
        for tb in ['die','bar']:
            await pg.click(f'[data-t={tb}]');await pg.wait_for_timeout(1800)
        t=await pg.evaluate("document.querySelector('#contact').offsetTop");await glide(t,2000);await pg.wait_for_timeout(1500)
        await glide(H,1200);await pg.wait_for_timeout(1000)
        await ctx.close();await b.close()
asyncio.run(main())
