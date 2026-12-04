import sys,re,json,asyncio
sys.path.insert(0,'/home/claude/gen')
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/claude/gen/make.py')
src=open('/home/claude/gen/make.py').read().split("import os\nos.chdir")[0]
ns={}; exec(src,ns)
poster,days=ns['poster'],ns['days']
day1=dict(file='Day1-Found.dc.html',title='Day 1',eyebrow='When customers search for you',h1a='Do they find you,',h1b='or your competitor?',body='One team for your whole online presence, on Google and in AI search. You run your business. We handle the rest.',items=['Website design and build','Domain registration','Hosting','Business email addresses','SEO: found on Google','AEO: found in AI answers','Analytics','Website health checks','Maintenance and updates','WhatsApp chat built in'],chipSize=24,h1Size=68)
NEW=[
dict(lead='purple',file='x',title='Sat 5 Dec 06:00',eyebrow='Business email',h1a='you@yourbusiness beats',h1b='yourbusiness@gmail.',body='Every TLC website includes a professional email on your own domain. Your email works while your monthly service is active.',items=['Matches your website','Works on phone and PC','Set up for you','Looked after by us'],h1Size=54,cta='Tell us what you need'),
dict(lead='green',file='x',title='Sat 5 Dec 12:00',eyebrow='Quick website tip',h1a='Can visitors tell what you do',h1b='at a glance?',body='When someone lands on your website, the top of the page should answer their first questions straight away.',items=['What you do','Where you work','How to contact you','A clear next step'],cta='Let us take a look'),
dict(lead='yellow',file='x',title='Sat 5 Dec 18:00',eyebrow='AEO tip',h1a='Are your business details',h1b='the same everywhere?',body='Google and AI assistants trust businesses whose details match across the web. Mixed details make you harder to recommend.',items=['Same business name','Same address and area','Same phone number','Same opening hours'],cta='Get found in AI answers'),
dict(lead='purple',file='x',title='Sun 6 Dec 06:00',eyebrow='Planning for the new year?',h1a='New year, new business?',h1b='Start with a proper website.',body='Get your online presence ready before the new year starts, so customers can find you and trust you from day one.',items=['Your own domain name','A website for every phone','Business email','Found on Google and in AI'],cta='Start with a website',h1Size=70),
dict(lead='green',file='x',title='Sun 6 Dec 12:00',eyebrow='Made to fit',h1a='Three businesses.',h1b='Three different websites.',body='An appliance repair business, a logistics company and a church community. Each website designed and built by TLC around the people it serves.',items=['B A Appliances Spares and Repairs','Skosana JR Logistics','RCA Charisma'],cols=1,cta='Yours could be next'),
dict(lead='yellow',file='x',title='Sun 6 Dec 18:00',eyebrow='You run your business',h1a='Your website,',h1b='without the headache.',body='We handle the technical side from start to finish. Every website includes your domain, hosting and a business email. Your email works while your monthly service is active.',items=['Design and build','Domain and hosting','Business email','Updates when you need them'],cta='Tell us what you need'),
dict(lead='purple',file='x',title='Mon 7 Dec 06:00',eyebrow='Mobile check',h1a='Does your website work',h1b='on a phone?',body='Many of your customers will see your website on a phone first. Try yours today and check these four things.',items=['Text easy to read','Buttons easy to tap','Pages load quickly','Contact details easy to find'],cta='Let us check it for you'),
dict(lead='green',file='x',title='Mon 7 Dec 12:00',eyebrow='Analytics',h1a='Do you know who visits',h1b='your website?',body='Analytics shows how people find you and what they look at, so you know what is working and what to improve.',items=['How people find you','Which pages they visit','What they click on','What to improve next'],cta='See what is working'),
dict(lead='yellow',file='x',title='Mon 7 Dec 18:00',eyebrow='Website makeover',h1a='Website looking tired?',h1b='Give it a fresh start.',body='An old website can make a good business look out of date. We redesign it, host it and keep it looking sharp.',items=['A fresh, modern design','Works on every phone','SEO and AEO built in','WhatsApp chat built in'],cta='Tell us what you need'),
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
