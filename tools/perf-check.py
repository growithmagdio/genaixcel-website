import asyncio,sys,json
from playwright.async_api import async_playwright
async def run(mobile):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist"])
        ctx=await b.new_context(viewport={'width':390,'height':844} if mobile else {'width':1440,'height':900})
        pg=await ctx.new_page()
        cdp=await ctx.new_cdp_session(pg)
        await cdp.send('Network.enable')
        # simulate fast 4G-ish: 9 Mbps down, 60ms RTT
        await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':60,'downloadThroughput':9e6/8,'uploadThroughput':3e6/8})
        reqs=[]
        pg.on('requestfinished',lambda r:reqs.append(r))
        t0=asyncio.get_event_loop().time()
        await pg.goto('http://localhost:8765/',wait_until='domcontentloaded')
        dcl=asyncio.get_event_loop().time()-t0
        # time until intro hidden
        await pg.wait_for_function("document.querySelector('#intro').classList.contains('out')",timeout=20000)
        intro=asyncio.get_event_loop().time()-t0
        await pg.wait_for_timeout(1500)
        tot=0;n=0
        for r in reqs:
            try:
                s=await r.sizes();tot+=s['responseBodySize'];n+=1
            except: pass
        print(('mobile' if mobile else 'desktop'),f'DCL {dcl:.2f}s  intro-out {intro:.2f}s  requests {n}  bytes {tot/1e6:.2f}MB')
        await b.close()
asyncio.run(run(False));asyncio.run(run(True))
