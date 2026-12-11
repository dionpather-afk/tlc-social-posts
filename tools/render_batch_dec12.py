import sys,re,json,asyncio
sys.path.insert(0,'/home/claude/gen')
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/claude/gen/make.py')
src=open('/home/claude/gen/make.py').read().split("import os\nos.chdir")[0]
ns={}; exec(src,ns)
poster,days=ns['poster'],ns['days']
day1=dict(file='Day1-Found.dc.html',title='Day 1',eyebrow='When customers search for you',h1a='Do they find you,',h1b='or your competitor?',body='One team for your whole online presence, on Google and in AI search. You run your business. We handle the rest.',items=['Website design and build','Domain registration','Hosting','Business email addresses','SEO: found on Google','AEO: found in AI answers','Analytics','Website health checks','Maintenance and updates','WhatsApp chat built in'],chipSize=24,h1Size=68)
NEW=[
dict(lead='green',file='x',title='Sat 12 Dec 06:00',eyebrow='Work has moved online',h1a="They don't drive past anymore.",h1b='They search for you.',body='When people need what you offer, they search on Google or ask an AI assistant. Will they find you, or someone else?',items=['Website design and build','SEO: found on Google','AEO: found in AI answers','Looked after by us'],h1Size=62,cta='Make sure they find you'),
dict(lead='yellow',file='x',title='Sat 12 Dec 12:00',eyebrow='Quick website tip',h1a='Every page needs',h1b='a clear next step.',body='Call, WhatsApp, book or fill in a form. Make the next step obvious on every page, so visitors know exactly how to get in touch.',items=['A clear button','Your phone number','WhatsApp chat','A short contact form'],cta='Let us take a look'),
dict(lead='purple',file='x',title='Sat 12 Dec 18:00',eyebrow='Found in AI answers',h1a='Say where you work,',h1b='in plain words.',body='Clear location details on your website help Google and AI assistants match you to people looking for your service nearby.',items=['The areas you serve','Where you are based','Your hours','Up-to-date contact details'],cta='Get found in AI answers'),
dict(lead='green',file='x',title='Sun 13 Dec 06:00',eyebrow='Hosting',h1a='Who hosts your website?',h1b='Do you know?',body="If you're not sure where your website lives, or who to call when it goes down, that's a risk. With TLC you have one team to call.",items=['Hosting','Maintenance and updates','Website health checks','One team to call'],cta='Tell us what you need'),
dict(lead='yellow',file='x',title='Sun 13 Dec 12:00',eyebrow='Built and looked after by TLC',h1a="We don't just build it",h1b='and walk away.',body='We build it. We host it. We look after it. Two websites we built and still look after:',items=['B A Appliances Spares and Repairs','RCA Charisma'],cols=1,cta='Yours could be next'),
dict(lead='purple',file='x',title='Sun 13 Dec 18:00',eyebrow='Website check',h1a='Old photos? Old hours?',h1b='Old contact details?',body='Out-of-date details make customers wonder if you are still open. Keep your website as current as your business.',items=['Services and products','Photos','Opening hours','Contact details'],cta='Let us update it'),
dict(lead='green',file='x',title='Mon 14 Dec 06:00',eyebrow='Use the quiet season',h1a='Plan your website now,',h1b='start the year ready.',body='Fill in a short form in your own words. We plan it with you, build it, host it and look after it.',items=['Website design and build','Domain and hosting','Business email','Maintenance and updates'],cta='Fill in the form'),
dict(lead='yellow',file='x',title='Mon 14 Dec 12:00',eyebrow='WhatsApp chat',h1a='Let customers WhatsApp you',h1b='straight from your website.',body='A WhatsApp chat button lets visitors message you in one tap, on the app they already use every day.',items=['WhatsApp chat button','Works on any phone','Messages come to you','Set up for you'],h1Size=62,cta='Tell us what you need'),
dict(lead='purple',file='x',title='Mon 14 Dec 18:00',eyebrow='Try this today',h1a='Search for your service',h1b='in your area.',body="Search the way a customer would. If other businesses show up and you don't, SEO can help you get found on Google.",items=['Clear service pages','Your area named','Fast on phones','Looked after monthly'],cta='Get found on Google'),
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
