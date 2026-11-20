import json,re
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent; U='http://127.0.0.1:8678'; secret=__import__('os').environ['ADMIN_PASSWORD']
report={}
with sync_playwright() as pw:
 b=pw.chromium.launch(); p=b.new_page(viewport={'width':1440,'height':1000}); q=p.request
 urls=set(); missing=[]
 for lang in ('ar','en'):
  for f in (R/'pages'/lang).glob('*.html'):
   path=f'/{lang}/'+('' if f.stem=='home' else f.stem); r=q.get(U+path);assert r.ok,path
   for link in re.findall(r'(?:href|src)="(/[^"#]+)',r.text()):urls.add(link)
 for path in sorted(urls):
  if not path.endswith('-desktop.png'):assert q.get(U+path).ok,path
 report['checked_internal_links']=len([x for x in urls if not x.endswith('-desktop.png')]);report['public_pages']=sum(1 for _ in (R/'pages').glob('*/*.html'))
 for k in ('opencv','sklearn','transformers','projects','contact'):
  p.goto(U+'/ar/'+k);p.locator('h1').wait_for();p.screenshot(path=R/f'static/{k}-desktop.png',full_page=k in ('opencv','sklearn','transformers'))
  assert q.get(U+f'/static/{k}-desktop.png').ok
 assert q.get(U+'/api/admin/messages').status==401
 assert q.post(U+'/api/login',data={'secret':'ابو روما'}).status==401
 assert q.post(U+'/api/contact',data={'name':'test','email':'test@example.com','message':'test'},headers={'Origin':'https://example.org'}).status==403
 p.goto(U+'/ar/contact');p.locator('[name=name]').fill('مستخدم اختبار');p.locator('[name=email]').fill('test@example.com');p.locator('[name=message]').fill('رسالة اختبار متجر');p.locator('#contact button').click();token=p.locator('#output code').inner_text();assert len(token)>30
 p.evaluate("for(let i=0;i<30;i++)document.querySelector('#portrait').click()");p.wait_for_url('**/ar/admin');p.locator('[name=secret]').fill(secret);p.locator('#login button').click(); box=p.locator('#messages .card').filter(has_text='رسالة اختبار متجر');box.locator('textarea').fill('رد التحقق المحلي');box.locator('button').click();box.get_by_text('حُفظ الرد').wait_for();p.locator('#logout').click();p.locator('#login').wait_for()
 p.goto(U+'/ar/inbox');p.locator('[name=token]').fill(token);p.locator('#thread button').click();p.get_by_text('رد التحقق المحلي',exact=False).wait_for()
 assert q.post(U+'/api/thread',data={'token':'not-a-token'}).status==404
 p.goto(U+'/ar/assistant');p.locator('[name=question]').fill('كيف أستخدم nlp.train');p.locator('#ask button').click();p.locator('#output a').first.wait_for();assert 'nlp.train' in p.locator('#output').inner_text();p.locator('#stats').click();p.get_by_text('مشاهدات موثقة تقريبياً',exact=False).wait_for()
 p.set_viewport_size({'width':390,'height':844});p.goto(U+'/ar/');assert p.evaluate('document.documentElement.scrollWidth<=window.innerWidth');p.screenshot(path=R/'static/home-mobile.png');p.get_by_role('link',name='English',exact=True).click();p.wait_for_url('**/en/');assert p.locator('html').get_attribute('dir')=='ltr'
 report.update(browser=b.version,contact_reply_roundtrip=True,login_logout=True,portrait_30=True,wrong_secret_denied=True,cross_origin_denied=True,invalid_tracking_denied=True,local_reference=True,activity_button=True,mobile_switch=True,live_openrouter=False,render_deployed=False)
 b.close()
(R/'site-verification.json').write_text(json.dumps(report,indent=2));print(report)
