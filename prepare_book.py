import sys,json,re
from pathlib import Path
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parent; out=Path(sys.argv[1]); P=Path(sys.argv[2]); d=Document();sec=d.sections[0];sec.left_margin=sec.right_margin=Inches(.72)
def bidi(p,on=True):
 if on:
  e=OxmlElement('w:bidi');p._p.get_or_add_pPr().append(e);p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
 return p
for name in ('Normal','Title','Heading 1','Heading 2','Heading 3'):
 s=d.styles[name];s.font.name='Noto Naskh Arabic';s.font.color.rgb=RGBColor.from_string('123449');f=s.element.get_or_add_rPr().rFonts;f.set(qn('w:cs'),'Noto Naskh Arabic')
d.styles['Normal'].font.size=Pt(12)
s=d.styles.add_style('CodeBlock',WD_STYLE_TYPE.PARAGRAPH);s.font.name='DejaVu Sans Mono';s.font.size=Pt(8);s.paragraph_format.space_after=Pt(0)
def p(s):return bidi(d.add_paragraph(s),bool(re.search('[؀-ۿ]',s)))
def heading(s,i):bidi(d.add_heading(s,i),bool(re.search('[؀-ۿ]',s)))
def code(s):
 for line in s.splitlines():d.add_paragraph(line,'CodeBlock')
 d.add_paragraph()
def image(n,w=5.8):
 f=R/'static'/n
 if f.exists():d.add_picture(str(f),width=Inches(w));d.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER

def page(slug,skip=False):
 soup=BeautifulSoup((R/'pages/ar'/f'{slug}.html').read_text(),'html.parser')
 for e in soup.find_all(['h1','h2','h3','p','pre','li','img']):
  if e.find_parent('pre') or (e.name=='li' and e.find_parent('li')):continue
  if skip and e.name=='pre':continue
  if e.name=='img':image(e['src'].split('/')[-1],4);continue
  txt=e.get_text(' ',strip=True)
  if e.name=='pre':code(e.get_text());continue
  if not txt:continue
  if e.name.startswith('h'):heading(txt,int(e.name[1]))
  elif e.name=='li':p('• '+txt)
  else:p(txt)
heading('AlFarouq AI — الدليل الشامل من الصفر إلى الاحتراف',0)
p('الإصدار 0.3.0a1 • مرجع تدريبي وهندسي • حقوق التأليف © 2026 خالد سلمان، اليمن')
image('khalid-salman.jpg',2.35)
p('المهندس خالد سلمان · هندسة حلول الذكاء الاصطناعي · khalidsalman7140@gmail.com')
p('الكود الأصلي للإصدار Apache-2.0. الصورة والهوية محفوظتان وفق شروطهما المستقلة. تخضع الأدوات والأوزان الخارجية لتراخيصها.')
p('https://pypi.org/project/alfarouqai/0.3.0a1/')
heading('مسار القراءة',1);p('ابدأ بالتثبيت والمشاريع، ثم ارجع إلى كتالوج الخدمات والأمثلة ومرجع API. يمكن استخدام جزء التنقل في Word للانتقال بين العناوين.')
d.add_page_break();heading('من الفكرة إلى الإصدار',1)
p('0.1: نواة خفيفة وواجهة موحدة. 0.2: محركات محلية ونماذج وبحث متجهي. 0.3.0a1: تطبيقات عربية وصناعية ومالية وموصلات إضافية وبوابة نماذج. تحقق وجود الإصدار على PyPI؛ هذا الدليل لا ينشر إصداراً جديداً.')
heading('البنية الداخلية',1)
table=d.add_table(rows=0,cols=2);table.style="Light Shading Accent 1"
for cells in [("المرحلة","المسؤولية"),("AI → Client.plan","تحديد المهمة"),("Registry → Handler","التحقق وتشغيل المحرك"),("Result → export","إرجاع النتائج والتصدير")]:
 row=table.add_row()
 for cell,text in zip(row.cells,cells):cell.text=text;bidi(cell.paragraphs[0],bool(re.search("[؀-ۿ]",text)))
p("مسار البيانات: طلب المستخدم ← الموجّه ← عقد الخدمة ← المحرك ← النتيجة القابلة للتصدير.")
for a,b in [('AI / Client.plan','توجيه الطلب وتحديد المدخلات'),('Registry / Capability','عقد الخدمة واسمها ومتطلباتها'),('Config','حدود التنفيذ والموافقة والخيارات'),('Handler / engine','تشغيل المحرك الاختياري وإعادة النتيجة'),('Result','البيانات والمحرك والتحذيرات والمصدر والتصدير')]:p(a+' → '+b)
for slug in ('philosophy','install','models','build','projects','comparison','benchmarks','opencv','sklearn','transformers','troubleshoot','contribute','faq'):
 page(slug)
 if slug in ('opencv','sklearn','transformers'):image(slug+'-desktop.png',5.9)
heading('اختبار الإصدار والنشر',1);p('تقرير الإصدار السابق: 133 اختباراً على wheel، و88 اختباراً في مسار النواة، و61 مثالاً منفذاً؛ ليست نتائج إعادة اختبار الحزمة ضمن بناء الموقع. المقارنات الثلاث أعلاه أجريت لهذا التسليم. لا اختبار حي لـ OpenRouter أو نشر Render.')
code('python -m build\npython -m twine check dist/*\n# Upload only after owner review and authentication.')
p('راجع متطلبات المصادر وحدود GitHub/PyPI، ولا ترفع دليل المالك أو إعدادات الأسرار. لا تعدّ نجاح التحزيم مراجعة أمان.')
d.add_page_break();page('services');d.add_page_break();page('code');d.add_page_break();page('api')
foot=sec.footer.paragraphs[0];foot.alignment=1;foot.add_run('AlFarouq AI · 0.3.0a1   |   ');field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');foot._p.append(field)
d.core_properties.title='AlFarouq AI — الدليل الشامل من الصفر إلى الاحتراف';d.core_properties.author='Khalid Salman';d.save(out/'AlFarouq-AI-Complete-Guide-AR.docx');print(len(d.paragraphs),'paragraphs')
