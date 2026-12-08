import sys,re,json,asyncio
sys.path.insert(0,'/home/claude/gen')
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/claude/gen/make.py')
src=open('/home/claude/gen/make.py').read().split("import os\nos.chdir")[0]
ns={}; exec(src,ns)
poster,days=ns['poster'],ns['days']
day1=dict(file='Day1-Found.dc.html',title='Day 1',eyebrow='When customers search for you',h1a='Do they find you,',h1b='or your competitor?',body='One team for your whole online presence, on Google and in AI search. You run your business. We handle the rest.',items=['Website design and build','Domain registration','Hosting','Business email addresses','SEO: found on Google','AEO: found in AI answers','Analytics','Website health checks','Maintenance and updates','WhatsApp chat built in'],chipSize=24,h1Size=68)
NEW=[
dict(lead='green',file='x',title='Wed 9 Dec 06:00',eyebrow='Every TLC website includes',h1a='Your own domain.',h1b='Your own business email.',body='Look professional from day one. Every TLC website comes with your own web address, hosting and a business email. Your email works while your monthly service is active.',items=['Your own web address','Hosting','Business email','Set up for you'],h1Size=66,cta='Tell us what you need'),
dict(lead='yellow',file='x',title='Wed 9 Dec 12:00',eyebrow='Quick website tip',h1a='Show the real you:',h1b='use your own photos.',body='Photos of your team, your work and your premises help visitors see who they are dealing with before they get in touch.',items=['Your team','Your work','Your premises','Your products'],cta='Let us take a look'),
dict(lead='purple',file='x',title='Wed 9 Dec 18:00',eyebrow='AEO tip',h1a='Ask an AI assistant',h1b='about your business.',body='Try it today: ask an AI assistant who offers your service in your area. If your business is not mentioned, AEO (answer engine optimisation) can help.',items=['Clear service pages','Where you work','Up-to-date details','Plain-English answers'],cta='Get found in AI answers'),
dict(lead='green',file='x',title='Thu 10 Dec 06:00',eyebrow='Domain registration',h1a='Got a business name?',h1b='Grab the domain.',body='Your web address is part of your brand. Register it early, then put your website and business email on it.',items=['Domain registration','Business email on it','A website to match','Hosting looked after'],cta='Tell us what you need'),
dict(lead='yellow',file='x',title='Thu 10 Dec 12:00',eyebrow='Built by TLC',h1a='Every business is different.',h1b='So is every website we build.',body='We start with how your customers find and contact you, then design around that. Two websites we built and look after:',items=['B A Appliances Spares and Repairs','RCA Charisma'],cols=1,h1Size=64,cta='Yours could be next'),
dict(lead='purple',file='x',title='Thu 10 Dec 18:00',eyebrow='SEO tip',h1a='Does each service',h1b='have its own page?',body='A separate page for each service gives Google a clearer picture of what you offer, and helps customers find exactly what they need.',items=['One service per page','Clear page titles','Where you work','A way to contact you'],cta='Get found on Google'),
dict(lead='green',file='x',title='Fri 11 Dec 06:00',eyebrow='Festive season tip',h1a='Closing over the holidays?',h1b='Say so on your website.',body='Put your holiday hours and the date you reopen on your website and Google profile, so customers know when to expect you.',items=['Holiday opening hours','The date you reopen','Who to contact meanwhile','The same on Google'],h1Size=66,cta='Let us update it'),
dict(lead='yellow',file='x',title='Fri 11 Dec 12:00',eyebrow='Business email',h1a='Every email you send',h1b='can carry your brand.',body='With an address on your own domain, every message shows your business name. Every TLC website includes one. Your email works while your monthly service is active.',items=['you@yourbusiness','Set up for you','Works on phone and PC','Looked after by us'],cta='Tell us what you need'),
dict(lead='purple',file='x',title='Fri 11 Dec 18:00',eyebrow='How it works',h1a='Getting a website',h1b='is easier than you think.',body='Fill in a short form in your own words. No tech knowledge needed. We take it from there.',items=['1. Fill in the short form','2. We plan it with you','3. We design and build it','4. We host it and look after it'],cols=1,cta='Fill in the form'),
]
alld=NEW
FONTS='''@font-face{font-family:Syne;font-weight:700;src:url(node_modules/@fontsource/syne/files/syne-latin-700-normal.woff2)}
@font-face{font-family:Syne;font-weight:800;src:url(node_modules/@fontsource/syne/files/syne-latin-800-normal.woff2)}
@font-face{font-family:Inter;font-weight:400;src:url(node_modules/@fontsource/inter/files/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(node_modules/@fontsource/inter/files/inter-latin-700-normal.woff2)}'''
def static(h, vertical):
    h=h.replace('<script src="./support.js"></script>','')
    h=re.sub(r'<link[^>]*fonts\.g[^>]*>','',h)
    h=h.replace('<x-dc>','').replace('</x-dc>','').replace('<helmet>','').replace('</helmet>','')
    h=re.sub(r'<script type="text/x-dc".*?</script>','',h,flags=re.S)
    h=h.replace('{{ footerLeft }}','Link in bio').replace('/_blob/1195e0fa49338d91f8364d3ed921bb53','tlc-logo.png')
    h=h.replace('<style>','<style>'+FONTS)
    if vertical:
        h=h.replace('width: 1080px; height: 1350px','width: 1018px; height: 1811px; zoom: 1.06').replace('padding: 64px 72px','padding: 160px 66px 300px 66px').replace('gap: 34px','gap: 44px').replace('width: 1080px; height: 16px','width: 1018px; height: 16px').replace('height: 1350px; background','height: 1811px; background')
    return h
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        out=[]
        for i,d in enumerate(alld,1):
            for v in (False,True):
                html=static(poster(d),v)
                fn=f'post{i}-{"vertical" if v else "feed"}'
                open(fn+'.html','w').write(html)
                await pg.set_viewport_size({'width':1080,'height':1920 if v else 1350})
                await pg.goto('file:///home/claude/render/'+fn+'.html'); await pg.wait_for_timeout(300)
                over=await pg.evaluate("(()=>{const r=document.querySelector('body > div');const kids=[...r.children].filter(c=>getComputedStyle(c).position!=='absolute');const last=kids[kids.length-1].getBoundingClientRect();return {bottom:Math.round(last.bottom),H:r.clientHeight,overflow:r.scrollHeight>r.clientHeight,hover:Math.max(...[...r.querySelectorAll('h1,p,span')].map(e=>e.scrollWidth-e.clientWidth))}})()")
                await pg.screenshot(path=fn+'.png')
                out.append((fn,over))
        for o in out: print(o)
        await b.close()
asyncio.run(main())
