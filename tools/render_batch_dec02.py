import sys,re,json,asyncio
sys.path.insert(0,'/home/claude/gen')
import importlib.util
spec=importlib.util.spec_from_file_location('m','/home/claude/gen/make.py')
src=open('/home/claude/gen/make.py').read().split("import os\nos.chdir")[0]
ns={}; exec(src,ns)
poster,days=ns['poster'],ns['days']
day1=dict(file='Day1-Found.dc.html',title='Day 1',eyebrow='When customers search for you',h1a='Do they find you,',h1b='or your competitor?',body='One team for your whole online presence, on Google and in AI search. You run your business. We handle the rest.',items=['Website design and build','Domain registration','Hosting','Business email addresses','SEO: found on Google','AEO: found in AI answers','Analytics','Website health checks','Maintenance and updates','WhatsApp chat built in'],chipSize=24,h1Size=68)
NEW=[
dict(lead='purple',file='x',title='Wed 2 Dec 06:00',eyebrow='All in one',h1a='Domain. Hosting. Business email.',h1b='All included.',body='Every TLC website comes with your own web address, hosting and a professional email on your domain. Your email works while your monthly service is active.',items=['Your own web address','Hosting set up for you','you@yourbusiness email','Looked after by us'],cta='Tell us what you need',h1Size=68),
dict(lead='green',file='x',title='Wed 2 Dec 12:00',eyebrow='Quick website tip',h1a='Can customers reach you',h1b='in one tap?',body='If people have to hunt for your number, many will simply move on. Make contacting you the easiest thing on your website.',items=['WhatsApp chat button','Tap-to-call number','A short enquiry form','Clear opening hours'],cta='Let us set it up'),
dict(lead='yellow',file='x',title='Wed 2 Dec 18:00',eyebrow='AEO tip',h1a='Answer the questions',h1b='your customers ask.',body='AI assistants look for clear, simple answers. When your website answers real customer questions, it is easier for AI to understand and mention you.',items=['What do you offer?','Where do you work?','How do people contact you?','Why choose you?'],cols=1,cta='Get found in AI answers'),
dict(lead='purple',file='x',title='Thu 3 Dec 06:00',eyebrow='Opening something new?',h1a='Get online',h1b='before you open your doors.',body='People will look you up before they visit, call or buy. Have a professional website ready from your very first day.',items=['Your own domain name','A website for every phone','Business email','Found on Google'],cta='Start with a website'),
dict(lead='green',file='x',title='Thu 3 Dec 12:00',eyebrow='See our work',h1a='Our websites are live.',h1b='Go take a look.',body='Websites designed and built by TLC, each one made around the business it serves.',items=['B A Appliances Spares and Repairs','Skosana JR Logistics','RCA Charisma'],cols=1,cta='Yours could be next'),
dict(lead='yellow',file='x',title='Thu 3 Dec 18:00',eyebrow='First impressions count',h1a='Look professional',h1b='from day one.',body='Every TLC website comes with your own web address, hosting and a business email. Your email works while your monthly service is active.',items=['Website design and build','Domain registration','Hosting','Professional business email'],cta='Tell us what you need'),
dict(lead='purple',file='x',title='Fri 4 Dec 06:00',eyebrow='Website health check',h1a='When did someone last',h1b='check your website?',body='Things quietly break over time. A health check shows what is working, what is not and what to fix first.',items=['Speed on phones','Broken links and pages','Contact forms working','Security and renewals'],cta='Book a health check'),
dict(lead='green',file='x',title='Fri 4 Dec 12:00',eyebrow='SEO tip',h1a='Being online is not the same as',h1b='being found.',body='Google needs clear signals to show your business to the right people. A few basics make a real difference.',items=['Clear page titles','Your services and area named','Fast on mobile','Google Business Profile'],h1Size=66,cta='Get found on Google'),
dict(lead='yellow',file='x',title='Fri 4 Dec 18:00',eyebrow='One team for everything',h1a='One team. One number.',h1b='Your website sorted.',body='No more chasing different people for different things. We build it. We host it. We look after it.',items=['Design and build','Domain and hosting','Business email','SEO and AEO','Analytics','Maintenance and updates'],cta='Tell us what you need'),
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
                fn=f'new{i}-{"vertical" if v else "feed"}'
                open(fn+'.html','w').write(html)
                await pg.set_viewport_size({'width':1080,'height':1920 if v else 1350})
                await pg.goto('file:///home/claude/render/'+fn+'.html'); await pg.wait_for_timeout(300)
                over=await pg.evaluate("(()=>{const r=document.querySelector('body > div');const kids=[...r.children].filter(c=>getComputedStyle(c).position!=='absolute');const last=kids[kids.length-1].getBoundingClientRect();return {bottom:Math.round(last.bottom),H:r.clientHeight,overflow:r.scrollHeight>r.clientHeight}})()")
                await pg.screenshot(path=fn+'.png')
                out.append((fn,over))
        for o in out: print(o)
        await b.close()
asyncio.run(main())
