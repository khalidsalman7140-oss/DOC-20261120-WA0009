import os,sys,json,time,statistics,platform,subprocess,resource,csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CASES={
'opencv':('import os\nfrom alfarouqai import AI\nr=AI("image.analyze", task="image.analyze", image=os.environ["PHOTO"])\nreturn {k:r.data[k] for k in ("width","height","face_count","mean_rgb")}', 'import os,cv2,numpy as np\nim=cv2.imdecode(np.fromfile(os.environ["PHOTO"],dtype=np.uint8),cv2.IMREAD_COLOR)\ngray=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)\ndet=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")\nfaces=det.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize=(30,30))\nreturn dict(width=im.shape[1],height=im.shape[0],face_count=len(faces),mean_rgb=cv2.mean(im)[:3][::-1])'),
'sklearn':('import os\nfrom alfarouqai import Client\nr=Client().run("nlp.train",data=os.environ["CSV"],text_column="text",target="label")\nreturn {k:r.data[k] for k in ("accuracy","f1_macro","test_rows","rows")}', 'import os,csv\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import Pipeline\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score,f1_score\nwith open(os.environ["CSV"],encoding="utf-8") as f: rows=list(csv.DictReader(f))\nx,y=zip(*[(r["text"],r["label"]) for r in rows])\na,b,c,d=train_test_split(list(x),list(y),test_size=.25,random_state=42,stratify=y)\np=Pipeline([("tfidf",TfidfVectorizer(analyzer="char",ngram_range=(2,5),max_features=20000,sublinear_tf=True)),("classifier",LogisticRegression(max_iter=400,random_state=42))])\np.fit(a,c)\nz=p.predict(b)\nreturn dict(accuracy=float(accuracy_score(d,z)),f1_macro=float(f1_score(d,z,average="macro")),test_rows=len(d),rows=[dict(actual=a,prediction=str(b)) for a,b in zip(d,z)])'),
 'transformers':('import os\nfrom alfarouqai import AI\nr=AI("What is the capital of France?",model=os.environ["MODEL"],device="cpu",max_new_tokens=24)\nreturn r.data["text"]', 'import os,torch\nfrom transformers import AutoTokenizer,AutoModelForCausalLM\ntorch.set_num_threads(2)\np=os.environ["MODEL"]\nt=AutoTokenizer.from_pretrained(p,local_files_only=True,trust_remote_code=False)\nm=AutoModelForCausalLM.from_pretrained(p,local_files_only=True,trust_remote_code=False,use_safetensors=True,torch_dtype=torch.float32).eval()\ns=t.apply_chat_template([dict(role="system",content="You are a helpful assistant. Be concise and accurate."),dict(role="user",content="What is the capital of France?")],tokenize=False,add_generation_prompt=True)\nx=t(s,return_tensors="pt",truncation=True,max_length=1024)\nwith torch.inference_mode(): y=m.generate(**x,max_new_tokens=24,do_sample=False,pad_token_id=t.eos_token_id,use_cache=True)\nreturn t.decode(y[0,x["input_ids"].shape[1]:],skip_special_tokens=True).strip()')}
if __name__=='__main__':
 if len(sys.argv)>1:
  code=CASES[sys.argv[1]][int(sys.argv[2])];ns={};exec('def run():\n'+'\n'.join(' '+x for x in code.splitlines()),ns);start=time.perf_counter();res=ns['run']();print(json.dumps([time.perf_counter()-start,resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,res],ensure_ascii=False));sys.exit()
 from importlib.metadata import version
 env=os.environ.copy();env.update(PHOTO=str(ROOT/'static/khalid-salman.jpg'),CSV=str(ROOT/'static/sample-ar.csv'),OMP_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',USE_TF='0',HF_HUB_OFFLINE='1',MODEL=os.environ.get('MODEL','/home/user/alfarouq-models/smollm2-135m'))
 with open(env['CSV'],'w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['text','label']);
  for i in range(32):w.writerows([(f'هدف مباراة فريق كرة الدوري رقم {i}','رياضة'),(f'معالج برمجة حاسوب تطبيق رقمي رقم {i}','تقنية')])
 data={}
 for name,pair in CASES.items():
  sides=[]
  for side,code in enumerate(pair):
   runs=[json.loads(subprocess.check_output([sys.executable,__file__,name,str(side)],env=env,text=True).strip().splitlines()[-1]) for _ in range(3)];assert all(r[2]==runs[0][2] for r in runs)
   sides.append(dict(code='def run():\n'+'\n'.join('    '+x for x in code.splitlines())+'\nprint(run())',lines=len(code.splitlines())+2,seconds=statistics.median(r[0] for r in runs),rss_mib=max(r[1] for r in runs)/1024,output=runs[0][2],runs=runs))
  assert sides[0]['output']==sides[1]['output'],name
  data[name]=sides;print(name,'equal',[(round(x['seconds'],4),round(x['rss_mib'],1)) for x in sides],flush=True)
 (ROOT/'static/benchmarks.json').write_text(json.dumps(dict(environment=dict(python=platform.python_version(),os=platform.platform(),machine=platform.machine(),packages={k:version(k) for k in ['alfarouqai','torch','transformers','scikit-learn','opencv-python-headless']}),cases=data),ensure_ascii=False,indent=2))
