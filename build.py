from pathlib import Path
import json,html,inspect,re,shutil,ast
import markdown
from alfarouqai import Client
import alfarouqai
R=Path(__file__).resolve().parent
import os
P=Path(os.environ.get("ALFAROUQ_SOURCE", "../AlFarouqAI")).resolve()
def put(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def esc(x):return html.escape(str(x))
def md(s):return markdown.markdown(s,extensions=['tables','fenced_code','sane_lists'])
def pre(s):return '<pre><code>'+esc(s)+'</code></pre>'
corp=[]
def index(label,title,s,url):
 lines=s.splitlines(); start=0
 while start<len(lines):
  end=start+1;size=len(lines[start]);
  while end<len(lines) and size+len(lines[end])<2450:size+=len(lines[end])+1;end+=1
  corp.append(dict(label=label,title=f'{title} · L{start+1}–{end}',text='\n'.join(lines[start:end])[:4500],url=url));start=max(start+1,end-3) if end<len(lines) else end
navdata={'home':('الرئيسية','Home'),'philosophy':('الفلسفة','Philosophy'),'install':('التثبيت والتشغيل','Installation'),'services':('الخدمات','Services'),'code':('دليل الأكواد','Code guide'),'build':('بناء المشاريع','Build a project'),'models':('النماذج','Models'),'comparison':('المقارنة التقنية','Technical comparisons'),'benchmarks':('اختبارات الأداء','Benchmarks'),'opencv':('مقارنة OpenCV','OpenCV comparison'),'sklearn':('مقارنة scikit-learn','scikit-learn comparison'),'transformers':('مقارنة Transformers','Transformers comparison'),'projects':('المشاريع التطبيقية','Applied projects'),'troubleshoot':('حل المشكلات','Troubleshooting'),'contribute':('التطوير والمساهمة','Contribute'),'faq':('الأسئلة الشائعة','FAQ'),'api':('مرجع API','API reference'),'sources':('المصدر والتوثيق','Source & docs'),'assistant':('المساعد','Assistant'),'contact':('تواصل مع المهندس خالد سلمان','Contact Khalid Salman'),'admin':('لوحة الإدارة','Dashboard'),'inbox':('صندوق ردودي','My replies')}
bench=json.loads((R/'static/benchmarks.json').read_text()); nav={}
client=Client(); cs=client.capabilities(); guides={x.stem:x for x in (P/'examples/guide').glob('*.py')}
projects=[('arabic',[('nlp.train','nlp_train'),('nlp.similarity','nlp_similarity')],None),('sales',[('sales.forecast','sales_forecast')],None),('quality',[('industry.defects','industry_defects')],'difference.png'),('document',[('document.insights','document_insights'),('document.search','document_search')],None)]
shutil.copyfile(P/'reports/coding-guide-assets/industry.defects/difference.png',R/'static/difference.png')
for k in [P/'LICENSE',P/'NOTICE',P/'THIRD_PARTY_NOTICES.md',P/'identity/founder/LICENSE']:
 target='FOUNDER-LICENSE.txt' if 'identity' in k.parts else k.name;shutil.copyfile(k,R/target)
def example(name):return guides[name].read_text(encoding='utf-8')
def explain(line,a):
 x=line.strip(); kind='call' if any(z in x for z in ['ai.run','ai.sales','AI(']) else 'fixture' if any(z in x for z in ['fixture','workspace','PHOTO','ROOT']) else 'import' if x.startswith(('from ','import ')) else 'print' if x.startswith('print(') else 'setup'
 descriptions={'call':('يشغّل الخدمة بالمدخلات الموضحة ويحفظ كائن Result.','Runs the service with these inputs and saves the Result.'),'fixture':('يجهّز مساراً أو بيانات أمثلة محلية؛ استبدله بملفاتك عند التطبيق.','Prepares a local example path or fixture; substitute your data in real use.'),'import':('يستورد الأسماء المستخدمة لاحقاً.','Imports names used below.'),'print':('يحوّل النتيجة إلى قاموس ويطبعها.','Converts the result to a dictionary and prints it.'),'setup':('يضبط خطوة التهيئة أو متغيراً يستخدمه السطر التالي.','Sets up a variable or the next execution step.')}
 return descriptions[kind][0 if a else 1]
def annotated(s,a):return pre(s)+'<details><summary>'+('شرح الأسطر' if a else 'Line notes')+'</summary><ol>'+''.join('<li value="'+str(i)+'"><code>'+esc(v.strip())+'</code> — '+explain(v,a)+'</li>' for i,v in enumerate(s.splitlines(),1) if v.strip())+'</ol></details>'
for lang,j in [('ar',0),('en',1)]:
 a=j==0;t=lambda ar,en: ar if a else en; nav[lang]={k:v[j] for k,v in navdata.items()};nav[lang].update(founder=t('المهندس خالد سلمان · مؤسس AlFarouq AI · هندسة حلول الذكاء الاصطناعي · اليمن','Khalid Salman · AlFarouq AI founder · AI solutions engineering · Yemen'),services_offered=t(['الهوية البصرية والصور والديكور والشهادات','الفيديو والكتب الإلكترونية والعروض','دعم المشاريع التعليمية والعروض الجامعية','برمجة الأنظمة وتحليل البيانات'],['Brand identity, imagery, interiors and certificates','Video, e-books and presentations','Educational project support and presentations','Custom software and data analysis']))
 # Display metadata is not navigation.
 pages={}
 def link(k,txt=None):return f'<a href="/{lang}/{k}">{esc(txt or nav[lang][k])}</a>'
 quick='from alfarouqai import AI\nr = AI("حلل هذا النص", text="الذكاء الاصطناعي يساعد الطلاب.")\nprint(r.to_dict())\nr.export("report.json")'
 pages['home']=f'<section class="hero"><small>PYTHON · 0.3.0a1 · LOCAL FIRST</small><h1>AlFarouq AI</h1><p>{t("واجهة واحدة لخدمات النصوص والبيانات والرؤية والصوت والنماذج. ثبّت النواة ثم اختر المحرك الذي تحتاجه.","One Python interface for text, data, vision, speech and models. Install the core, then choose an engine.")}</p><a class="pill" href="/{lang}/install">{nav[lang]["install"]}</a></section><div class="grid">'+''.join(f'<div class="card">{link(k)}</div>' for k in ['services','code','projects','benchmarks','assistant','contact'])+'</div>'+pre(quick)+'<p><a href="https://pypi.org/project/alfarouqai/0.3.0a1/">PyPI 0.3.0a1</a> · <a href="https://www.kaggle.com/datasets/khalidahmedsalman/alfarouqai-python-ai-librarydata">Kaggle</a></p>'
 pages['philosophy']=md(t('تخفّض المكتبة تكرار إعداد المحركات؛ لا تستبدلها. للطلاب مسار سريع وتجارب قابلة للتكرار، وللمطور إعداد صريح وقدرات اختيارية. لمحترفي المصانع والبحث تعرض النتيجة والمحرك والتحذيرات ولا تعطي اعتماداً إنتاجياً. النص القصير موجّه محافظ وليس تفويضاً لأي عملية.','The library reduces repeated engine setup instead of replacing engines. Students get reproducible examples; developers retain explicit configuration and optional integrations. Researchers and industrial users receive structured results and caveats, not production certification. Prompt routing is deliberately conservative.'))
 pages['install']=pre('python -m venv .venv\n# Linux/macOS: source .venv/bin/activate\n# Windows: .\\.venv\\Scripts\\Activate.ps1\npython -m pip install "alfarouqai==0.3.0a1"\npython -m alfarouqai --version')+pre('python -m pip install "alfarouqai[ml,nlp]==0.3.0a1"\n# From unpacked project: python -m pip install .\n# From dist: python -m pip install dist/alfarouqai-0.3.0a1-py3-none-any.whl')+annotated(quick,a)+f'<p>{t("Python 3.10+ هدف الحزمة؛ التحقق المحلي Linux/Python 3.12. في VS Code/PyCharm اختر مفسر البيئة، وفي Jupyter/Colab/Kaggle ثبّت داخل النواة بـ %pip. دعم المنصات ليس مصفوفة تنفيذ مختبرة.","Python 3.10+ is targeted; Linux/Python 3.12 was tested. Select the environment in VS Code/PyCharm and install in the notebook kernel with %pip. Cloud platforms were not runtime-tested.")}</p>'+link('sources')
 pages['services']=''.join('<section class="card" id="'+esc(c['name'])+'"><h3>'+esc(c['name'])+'</h3><p>'+esc(c['description'])+'</p><p>'+t('إضافة / مدخلات مطلوبة: ','Extra / required inputs: ')+esc((c['extra'] or 'core/system'))+' · '+esc(', '.join(c['required']) or '—')+'</p>'+pre(str(inspect.signature(client.registry.get(c['name']).handler)))+f'<a href="/{lang}/code#{c["name"]}">{nav[lang]["code"]}</a></section>' for c in cs)
 codeparts=[]
 for c in cs:
  name=c['name']; f=guides.get(name.replace('.','_')); entry=('<h2 id="'+name+'">'+name+'</h2>')
  if f:
   entry+=annotated(f.read_text(),a); p=P/'reports/coding-guide-results'/f'{name}.json';
   if p.exists():entry+='<details><summary>'+t('مقتطف نتيجة سابقة','Prior result excerpt')+'</summary>'+pre(p.read_text()[:1000])+'</details>'
  else:entry+='<p>'+t('لا مثال موثّق بأوزان فعلية؛ لا يُحسب ضمن 61 مثالاً ناجحاً.','No weight-verified example; not counted among the 61 exercised paths.')+'</p>'
  codeparts.append(entry)
 pages['code']=f'<p>{t("أمثلة الإصدار مع بيانات fixtures. شغّل من جذر مكتبة AlFarouq AI وليس من مجلد الموقع. ثبّت الإضافات المذكورة في الخدمات.","Release examples use fixtures. Run from the library checkout, not the website folder. Install the matching extras from Services.")}</p>'+''.join(codeparts)
 pages['build']=md(t('1. عرّف المدخلات وحقوقها.\n2. افحصها باستخدام `data.profile` أو `document.read`.\n3. عيّن الخدمة صراحة وتحقق من التحذيرات.\n4. افصل التقييم عن التدريب.\n5. صدّر JSON وراجع النتيجة قبل دمجها في تطبيق.','1. Define the inputs and permissions.\n2. Profile them with `data.profile` or `document.read`.\n3. Select explicit tasks and review warnings.\n4. Separate evaluation and training.\n5. Export JSON and validate before integration.'))+link('projects')
 pages['projects']=''
 for title,items,img in projects:
  pages['projects']+=f'<section class="card"><h2>{esc(dict(arabic=t("تصنيف النصوص العربية","Arabic text classification"),sales=t("توقع المبيعات","Sales forecasting"),quality=t("مراقبة الجودة البصرية","Visual quality inspection"),document=t("البحث داخل المستندات","Document search"))[title])}</h2><p>{t("نفّذ المثال ببياناته التعليمية أولاً. راجع المخرج، ثم استبدل البيانات وقيّم النتائج مستقلاً.","Reproduce with the teaching fixture first. Inspect the output, then substitute your data and independently evaluate.")}</p>'
  for task,f in items:pages['projects']+='<h3>'+task+'</h3>'+annotated(example(f),a)+'<details open><summary>'+t('مخرج التنفيذ','Executed output')+'</summary>'+pre((P/'reports/coding-guide-results'/f'{task}.json').read_text()[:1600])+'</details>'
  if img:pages['projects']+=f'<img loading="lazy" src="/static/{img}" alt="Measured reference-image difference">'
  pages['projects']+='</section>'
 pages['models']=pre('from alfarouqai import AI, Config, prepare_model, model_plan\nprint(model_plan(7, precision_bits=16).to_dict())\ncfg = Config(allow_network=True, allow_model_download=True)\nprepare_model("smollm2-135m", config=cfg)\nprint(AI("Explain Python", model="smollm2-135m", device="auto", config=cfg).data)')+md(t('الأوزان خارج الموقع. تم تشغيل SmolLM2 وMiniLM وWhisper وMobileNet وSSDlite وLRASPP سابقاً محلياً. `device="auto"` لا يضمن سعة GPU أو توافقه. التقدير لا يتضمن كل ذاكرة KV. استخدم نموذجاً أصغر أو خادماً صريحاً عند ضيق الموارد.','Weights are not shipped. SmolLM2, MiniLM, Whisper, MobileNet, SSDlite, LRASPP were exercised previously. `device="auto"` is not a memory guarantee; model_plan omits some KV and runtime overhead. Use smaller weights or a suitable explicit server.'))+link('sources')
 pages['comparison']=md(t('OpenCV يمنح تحكماً مباشراً بالبكسلات. scikit-learn يتيح تخصيص التدريب والتحقق. Transformers يتيح اختيار الأجهزة والنماذج والتوليد. AlFarouq يضيف عقود مدخلات ونتائج وتوحيداً. LangChain إطار تركيب واسترجاع ووكلاء أوسع؛ لم يُختبر عددياً هنا. FAISS وPyTorch وTensorFlow أدوات محركة وليست بدائل متكافئة للمكتبة ككل؛ لم تُقارن رقمياً.','OpenCV gives direct pixel control; scikit-learn exposes custom training and validation; Transformers exposes devices, model internals and generation. AlFarouq wraps these with shared contracts. LangChain offers a broader orchestration ecosystem and was not benchmarked here. FAISS, PyTorch and TensorFlow are engines, not like-for-like library-wide alternatives; no numerical claims are made.'))+'<div class="grid">'+''.join('<div class="card">'+link(k)+'</div>' for k in bench['cases'])+'</div>'
 pages['benchmarks']='<p>'+t('ثلاث عمليات منفصلة لكل جانب. الزمن وسيط لقياس بارد يشمل الاستيراد وتحميل النموذج عند الحاجة؛ RSS ذروة العملية وليس ذاكرة GPU. العينات الصغيرة ليست معيار تفوق.','Three fresh processes per side. Median cold elapsed includes imports and model load where applicable; RSS is peak process memory, not GPU memory. Small fixtures do not establish superiority.')+'</p>'+pre(json.dumps(bench['environment'],indent=2))+'<p><a href="/static/benchmarks.json">JSON</a></p>'
 for name,sides in bench['cases'].items():
  cols=[]
  for label,side in zip(['AlFarouq AI',name],sides):cols.append(f'<section class="card"><h3>{label}</h3><p>{side["lines"]} LOC · {side["seconds"]:.3f} s · {side["rss_mib"]:.1f} MiB peak RSS</p>'+pre(side['code'])+'</section>')
  pages[name]=pages['benchmarks']+'<div class="compare">'+''.join(cols)+'</div><h2>'+t('المخرج المطابق','Matching output')+'</h2>'+pre(json.dumps(sides[0]['output'],ensure_ascii=False,indent=2))+f'<p>{t("الأسطر ليست مقياس صعوبة شاملاً؛ الطرف المباشر لا ينفّذ كل فحوص الغلاف. الدقة لا تُعمّم خارج عينة التصنيف؛ لا توجد تسميات مستقلة للرؤية ولا اختبار جودة لغة.","LOC is not a comprehensive complexity metric; the direct side omits some wrapper checks. Classifier accuracy is fixture-only; vision has no independent ground truth, and there is no language quality benchmark.")}</p><p><a href="/static/{name}-desktop.png">{t("لقطة المتصفح الفعلية","Actual browser screenshot")}</a></p>'
  pages['benchmarks']+=f'<section class="card">{link(name)} · '+ ' / '.join(f'{x["seconds"]:.3f} s' for x in sides)+'</section>'
 pages['troubleshoot']=md(t('**MissingDependency**: ثبّت الإضافة في المفسر نفسه.\n\n**ConsentRequired**: راجع النقل/التثبيت ووافق صراحة.\n\n**ValidationError**: راجع نوع الملف والأعمدة.\n\n**OOM**: استخدم أوزاناً أصغر أو خادماً منفصلاً.\n\n**المساعد ليس متصلاً**: اضبط متغيرات OpenRouter أو استخدم المراجع المحلية.','**MissingDependency**: install the extra in the same interpreter.\n\n**ConsentRequired**: review networking/install consent.\n\n**ValidationError**: inspect the file type and columns.\n\n**OOM**: use smaller weights or a separate server.\n\n**Assistant offline**: configure OpenRouter or use local references.'))
 pages['contribute']=md(t('أضف معالجاً lazy-import يعيد `Result`، سجّل `Capability`، اختبر نجاحه وفشله، أضف مثالاً واختبر wheel مثبتاً. لا تغير السلوك القديم بلا مهاجرة.','Add a lazy-import handler returning `Result`, register a `Capability`, test success and failure, and verify an installed wheel. Preserve existing behavior or provide a migration.'))+pre('python -m pytest\npython -m build\npython -m twine check dist/*')+link('sources')
 pages['faq']=md(t('**هل يحتاج مفتاحاً؟** النواة لا؛ مساعد الموقع الخارجي نعم.\n\n**هل كل خدمة تعمل على الهاتف؟** الموقع للقراءة؛ الحوسبة تحتاج Python وموارد.\n\n**هل تستبدل OpenCV أو Transformers؟** لا، تستعمل محركات بحسب الخدمة.\n\n**هل أستخدمها لمراقبة مصنع؟** اختبر بياناتك، ولا تعتمد عليها كنظام سلامة.\n\n**هل تعالج العربية؟** توجد معالجة وتصنيف عربي، لكن لا معيار جودة عام.','**Do I need a key?** Not for the core; hosted site chat needs a key.\n\n**Does everything run on a phone?** Read the site there; computation needs Python and resources.\n\n**Does it replace OpenCV or Transformers?** No; it wraps engines per task.\n\n**Can I use it for a factory?** Validate on your own data; it is not a safety system.\n\n**Arabic?** Arabic processing and classification are supported, not universal quality.'))
 pages['api']=md((P/f'docs/{lang}/api.md').read_text().replace('[Guide](guide.md) · [Capabilities](capabilities.md)',''))
 for name in alfarouqai.__all__ if hasattr(alfarouqai,'__all__') else [x for x in dir(alfarouqai) if not x.startswith('_')]:
  obj=getattr(alfarouqai,name); 
  if not callable(obj):continue
  try:sig=str(inspect.signature(obj))
  except (TypeError,ValueError):continue
  pages['api']+='<h2>'+esc(name)+'</h2>'+pre(name+sig)+'<p>'+esc(inspect.getdoc(obj) or '')+'</p>'
  if inspect.isclass(obj):
   for m,f in inspect.getmembers(obj,inspect.isfunction):
    if not m.startswith('_'):pages['api']+=pre(name+'.'+m+str(inspect.signature(f)))+'<p>'+esc(inspect.getdoc(f) or '')+'</p>'
 pages['sources']=''
 files=sorted((P/'src/alfarouqai').glob('*.py'))+sorted((P/f'docs/{lang}').glob('*.md'))+[P/f'USER_GUIDE_{lang.upper()}.md',P/'ALFAROUQ_AI_COMPLETE_CODING_GUIDE.md',P/'CHANGELOG.md',P/'LICENSING.md',P/f'reports/RELEASE_REPORT.{lang}.md',P/'CONTRIBUTING.md',P/'THIRD_PARTY_NOTICES.md',P/'pyproject.toml']
 for f in files:
  text=f.read_text(encoding='utf-8'); slug='ref-'+f.stem.lower().replace('_','-').replace('.','-');pages['sources']+=f'<p><a href="/{lang}/{slug}">{esc(f.relative_to(P))}</a></p>';pages[slug]='<h1>'+esc(f.name)+'</h1>'+pre(text); 
  if j==0 or f.suffix!='.py':index(f.stem,f.name,text,f'/{lang}/{slug}')
 for k,body in pages.items():put(R/f'pages/{lang}/{k}.html',(f'<h1>{esc(nav[lang][k])}</h1>' if k in nav[lang] and k!='home' else '')+body)
 for c in cs:
  n=c['name']; text=c['description']+'\n'+str(inspect.signature(client.registry.get(n).handler))
  if n.replace('.','_') in guides:text+='\n'+example(n.replace('.','_'))
  index(n,n,text,f'/{lang}/code#{n}')
 index('founder',nav[lang]['founder'],nav[lang]['founder']+' · khalidsalman7140@gmail.com · WhatsApp +967783701365 / +967779435445 · Telegram @kshskshg\nOnly public, owner-supplied biography. Not the owner’s identity or voice. Original library source Apache-2.0; founder assets separately reserved.',f'/{lang}/contact')
 for n,sides in bench['cases'].items():index(n,n,json.dumps(sides,ensure_ascii=False,indent=2),f'/{lang}/{n}')
put(R/'navigation.json',json.dumps(nav,ensure_ascii=False));put(R/'knowledge.json',json.dumps(corp,ensure_ascii=False));print('Generated public corpus:',len(corp),'chunks; services',len(cs))
