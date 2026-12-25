"""Private local runner. Python 3.10+, FFmpeg + ffprobe. No network in check, plan, cards or assemble."""
from pathlib import Path
import sys,os,json,subprocess,time,re,shutil,hashlib,argparse,csv,io
from urllib import request,parse
from decimal import Decimal
os.chdir(Path(__file__).resolve().parent)
def read(p):return Path(p).read_text(encoding='utf-8-sig')
def save(p,x):
 p=Path(p);tmp=p.with_suffix('.new')
 tmp.write_text(json.dumps(x,indent=2),encoding='utf8');tmp.replace(p)
def need(cond,msg):
 if not cond:raise SystemExit(msg)
def cmd(*a):
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y',*a],check=True)
def probe(p):
 return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(p)]))
film=json.loads(read('Queue.json'))
jobs=[q for q in film if q['engine']=='seedance']
pilots=['Q001','Q012','Q048','Q120']
def table(name):
 return list(csv.DictReader(io.StringIO(read(name))))
def reviewed(r):
 return (r['status'].strip().lower()=='accepted' and
         all(r[key].strip().lower()=='pass' for key in ('picture_qc','sound_qc','edit_qc')) and
         r['accepted_file'].strip().replace('\\','/')=='takes/'+r['shot']+'.mp4')
def reconcile():
 edits=table('Edit.csv');shots=table('Shot-Log.csv')
 need(len(edits)==len(shots)==len(film),'CSV row count differs from Queue.json')
 byshot={}
 for label,rows,key in [('Edit.csv',edits,'id'),('Shot-Log.csv',shots,'shot')]:
  ids=[r[key] for r in rows]
  need(len(set(ids))==len(ids) and set(ids)=={q['id'] for q in film},label+' has duplicate or missing IDs')
  byshot[label]={r[key]:r for r in rows}
 for i,q in enumerate(film):
  k=q['id'];e=byshot['Edit.csv'][k];s=byshot['Shot-Log.csv'][k]
  need(q['scene']==1+i//4 and s['scene']==str(q['scene']) and e['scene']==s['title']==q['title'],k+' scene mismatch')
  need(q['engine']==('local' if k=='Q119' else 'seedance'),k+' wrong engine')
  need(s['phase']==('Pilot' if k in pilots else 'Local credits' if k=='Q119' else 'Main'),k+' phase mismatch')
  for row in [e,s]:
   need(row['start']==q['start'] and row['out']==q['end'] and row['location']==q['location'],k+' CSV time or location mismatch')
   need(row['frame_in']==str(360*i) and row['frame_out_exclusive']==str(360*(i+1)),k+' frame mismatch')
  need(e['cast']==s['visible_cast']==' / '.join(q['cast']),k+' cast mismatch')
  need(s['voice_inputs']==' / '.join(q['voices']) and s['reference_order']==' / '.join(q['images']),k+' binding order mismatch')
  need(all(e[f]==q[f] for f in ('action','dialogue','sound')),k+' editorial mismatch')
  if k!='Q119':
   need(q['action'] in q['prompt'] and (k=='Q083' or q['dialogue'] in q['prompt']),k+' prompt mismatch')
  if k=='Q083':
   need(not q['voices'] and q['dialogue']==film[79]['dialogue'] and q['dialogue'] not in q['prompt'],k+' must use Q080 playback only')
 return byshot['Shot-Log.csv']
def update_api(k,entry,downloaded=False):
 path=Path('Shot-Log.csv');rows=table(path)
 r=next(x for x in rows if x['shot']==k)
 if r['status'].strip().lower() not in ('planned','submitted','downloaded'):return
 r.update(route='API',status='Downloaded' if downloaded else 'Submitted',job_record=entry['request_id'])
 tmp=path.with_suffix('.csv.tmp')
 with tmp.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 tmp.replace(path)
def pilot_gate(shots):
 missing=[k for k in pilots if not reviewed(shots[k]) or not Path('takes/'+k+'.mp4').is_file()]
 need(not missing,'Pilot review incomplete: '+', '.join(missing)+'. See START-HERE.md. No full batch submitted.')
 for k in pilots:verify(Path('takes/'+k+'.mp4'))
def check():
 need(len(film)==120 and len(jobs)==119,'Queue length')
 elements=json.loads(read('Elements.json'))
 for n,q in enumerate(film):
  need(q['id']==f'Q{n+1:03}' and q['duration']==15 and q['start']==time.strftime('%H:%M:%S',time.gmtime(n*15)) and q['end']==time.strftime('%H:%M:%S',time.gmtime((n+1)*15)),'Timing error')
  need(all(k in elements for k in q['images']),q['id']+' missing Element')
  need(set(q['voices'])<=set(q['cast']),q['id']+' speaker mismatch')
 need(film[118]['engine']=='local','Credit slot error')
 shots=reconcile()
 need(all(Path(n).is_file() for n in ('Titles.ass','Credits.ass','Q002.ass','Q037.ass','Q113.ass','Q117.ass')),'Missing title or credit overlay')
 print('CSV and queue match. Pilot reviews recorded:',sum(reviewed(shots[k]) for k in pilots),'/ 4. Local check only.')
 print('30:00 | 43200 frames | 119 Draft jobs | Q119 local |',len(elements),'Elements')
 print('ffmpeg',shutil.which('ffmpeg'),'ffprobe',shutil.which('ffprobe'))
def safeurl(s):
 u=parse.urlsplit(s)
 return u.scheme=='https' and u.hostname and not u.username and not u.password and u.hostname not in ('photos.google.com','photos.app.goo.gl','youtu.be','www.youtube.com','youtube.com')
def payload(q,c):
 refs=[];data=dict(duration=15,aspect_ratio='16:9',resolution='480p',draft=True,output_format='mp4',generate_audio=True)
 for typ,field,tag in [('images','image_urls','Image'),('voices','audio_urls','Audio')]:
  arr=[]
  for i,k in enumerate(q[typ],1):
   u=c[typ].get(k,'');need(safeurl(u),q['id']+' needs private, direct HTTPS media for '+k)
   arr.append(u);refs.append('@'+tag+' '+str(i)+' defines '+k.replace('_',' ') + (' voice only' if typ=='voices' else ' appearance'))
  need(len(arr)==len(set(arr)),q['id']+' duplicate '+typ+' inputs. Check bindings.')
  if arr:data[field]=arr
 data['prompt']='. '.join(refs)+'. '+q['prompt']
 return data
def api(path,body=None):
 key=os.environ['HF_KEY']
 req=request.Request('https://api.higgsfield.ai/'+path,data=None if body is None else json.dumps(body).encode(),headers={'Authorization':'Key '+key,'Content-Type':'application/json'})
 class NoRedirect(request.HTTPRedirectHandler):
  def redirect_request(self,*a):return None
 with request.build_opener(NoRedirect).open(req,timeout=90) as res:return json.load(res)
def fetch(q,path):
 need(safeurl(path),'Bad output URL')
 tmp=Path('takes/'+q['id']+'.part')
 with request.urlopen(path,timeout=180) as src,tmp.open('wb') as dst:shutil.copyfileobj(src,dst)
 verify(tmp);tmp.replace(tmp.with_suffix('.mp4'))
def verify(path):
 d=probe(path);v=next((x for x in d['streams'] if x['codec_type']=='video'),None)
 need(v and v['height']==480 and abs(v['width']/480-16/9)<.025 and abs(float(d['format']['duration'])-15)<.18 and abs(float(v.get('duration',d['format']['duration']))-15)<.18,str(path)+' wrong format or duration')
 need(any(x['codec_type']=='audio' for x in d['streams']),str(path)+' missing audio')
def run(args):
 shots=reconcile()
 if args.mode=='run' and args.batch=='all':pilot_gate(shots)
 need(Path('Bindings.json').is_file(),'Create private Bindings.json from example. See RUN.md')
 c=json.loads(read('Bindings.json'))
 batch=[q for q in jobs if args.batch=='all' or q['id'] in pilots]
 rate=Decimal(str(c['verified_rate_usd_per_second']));cap=Decimal(str(c['usd_ceiling']))
 need(rate.is_finite() and cap.is_finite() and rate>0 and cap>0,'Set verified positive rate and budget.')
 ledger=Path('Ledger.json');log=json.loads(read(ledger)) if ledger.exists() else {}
 need(set(log)<={x['id'] for x in jobs},'Ledger does not match this film.')
 if args.mode=='run':
  for k,entry in log.items():
   need(re.fullmatch('[a-zA-Z0-9_-]+',entry.get('request_id','')),k+' reconcile interrupted POST with provider before any new spend.')
   need(entry.get('status') in ['sent','queued','in_progress','processing','pending','running','completed'] or reviewed(shots[k]),k+' review failed job before new spend.')
  for q in batch:
   k=q['id'];r=shots[k];path=Path('takes/'+k+'.mp4')
   if path.exists():
    verify(path)
    need(r['status'].strip().lower() not in ('rejected','failed','hold'),k+' resolve flagged file before new spend')
    continue
   need(r['route'].strip().lower() in ('','api'),k+' belongs to another route. Reconcile before submitting.')
   if k not in log:
    need(r['status'].strip().lower()=='planned' and not r['job_record'].strip() and not r['accepted_file'].strip(),k+' existing work without matching ledger. Reconcile first.')
   else:
    need(not r['job_record'] or r['job_record']==log[k]['request_id'],k+' request ID mismatch')
    need(r['status'].strip().lower() in ('planned','submitted','downloaded'),k+' reconcile missing or flagged take before resuming')
 remaining=[q for q in batch if q['id'] not in log and not Path('takes/'+q['id']+'.mp4').exists()]
 total=sum(Decimal(x['reserved']) for x in log.values())+len(remaining)*15*rate
 print(len(remaining),'new jobs | cumulative reserved USD',total)
 need(total<=cap,'Ceiling exceeded. No new submissions.')
 for q in remaining:payload(q,c)
 if args.mode=='plan':return
 need(c['approved'] is True and c['region_and_model_verified'] is True and args.authorize_paid and os.getenv('HF_KEY'),'Missing authorization, model verification or HF_KEY')
 need(shutil.which('ffprobe'),'ffprobe required')
 Path('takes').mkdir(exist_ok=True)
 for q in sorted(batch,key=lambda x:x['id'] not in log):
  k=q['id'];p=Path('takes/'+k+'.mp4')
  if p.exists():verify(p);continue
  if k not in log:
   body=payload(q,c)
   log[k]={'reserved':str(rate*15),'status':'pending-reconcile','prompt_sha256':hashlib.sha256(body['prompt'].encode()).hexdigest()}
   save(ledger,log)
   result=api('bytedance/seedance-2.5/reference-to-video',body)
   log[k].update(request_id=result['request_id'],status='sent');save(ledger,log)
   update_api(k,log[k])
  rid=log[k].get('request_id','')
  need(re.fullmatch('[a-zA-Z0-9_-]+',rid),k+' interrupted during POST. Reconcile provider records before resuming.')
  for _ in range(240):
   res=api('requests/'+rid+'/status');state=res['status'].lower()
   log[k]['status']=state;save(ledger,log)
   if state=='completed':
    fetch(q,res['video']['url']);update_api(k,log[k],True);print(k,'downloaded');break
   need(state in ['queued','in_progress','processing','pending','running'],k+' '+state+' - review dashboard')
   time.sleep(10)
  else:raise SystemExit(k+' poll timeout. Rerun to resume.')
def cards():
 Path('edit').mkdir(exist_ok=True)
 cmd('-f','lavfi','-i','color=c=0xe8dec8:s=854x480:r=24:d=15','-f','lavfi','-i','anullsrc=r=48000:cl=stereo:d=15','-vf',r"vignette=PI/3.3,noise=alls=9:allf=t+u,ass=Credits.ass,fade=in:d=0.38,fade=out:st=14.3:d=0.7",'-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-c:a','pcm_s16le','edit/Q119.mkv')
def assemble():
 need(shutil.which('ffmpeg') and shutil.which('ffprobe'),'Install FFmpeg with libass')
 need(not Path('Christmas-0830-Draft.mp4').exists(),'Archive the existing draft before assembly.')
 paths=[Path('takes/'+q['id']+'.mp4') for q in jobs];missing=[x.stem for x in paths if not x.exists()]
 need(not missing,'Missing '+str(len(missing))+' takes including '+','.join(missing[:5]))
 shots=reconcile()
 unreviewed=[q['id'] for q in jobs if not reviewed(shots[q['id']])]
 need(not unreviewed,'Complete review in Shot-Log.csv for '+str(len(unreviewed))+' takes including '+','.join(unreviewed[:5]))
 for p in paths:verify(p)
 need(Path('MEMO80.wav').is_file(),'Export the isolated Q080 spoken memo to MEMO80.wav for Q083.')
 memo=probe('MEMO80.wav')
 need(1<float(memo['format']['duration'])<13 and len(memo['streams'])==1 and memo['streams'][0].get('channels')==1 and memo['streams'][0].get('sample_rate')=='48000','Memo must be mono 48 kHz, longer than 1 and shorter than 13 seconds.')
 cards()
 for q in jobs:
  k=q['id'];filters='fps=24,scale=854:480:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=0.2,trim=end_frame=360,setpts=PTS-STARTPTS'
  if k in ('Q001','Q002','Q037','Q113','Q117'):filters+=',ass=Titles.ass' if k=='Q001' else ',ass='+k+'.ass'
  if k=='Q120':filters+=',fade=out:st=14.5:d=0.5'
  inputs=['-i','takes/'+k+'.mp4'];af='[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end_sample=720000,asetpts=PTS-STARTPTS'
  if k=='Q083':
   inputs+=['-i','MEMO80.wav']
   af+='[room];[1:a]aresample=48000,highpass=f=280,lowpass=f=3800,adelay=1100:all=1[memo];[room][memo]amix=inputs=2:duration=first:normalize=0'
  cmd(*inputs,'-filter_complex',af+',afade=in:d=0.015,afade=out:st=14.97:d=0.03[a]','-map','0:v:0','-map','[a]','-vf',filters,'-pix_fmt','yuv420p','-c:v','libx264','-preset','fast','-crf','14','-c:a','pcm_s16le','edit/'+k+'.mkv')
 Path('edit/list.txt').write_text(''.join("file '"+q['id']+".mkv'\n" for q in film),encoding='ascii')
 cmd('-f','concat','-safe','1','-i','edit/list.txt','-map','0:v:0','-map','0:a:0','-c:v','copy','-af','aresample=48000:async=1:first_pts=0,apad,atrim=end_sample=86400000','-c:a','aac','-b:a','256k','-video_track_timescale','24000','-movflags','+faststart','Christmas-0830-Draft.mp4')
 out=probe('Christmas-0830-Draft.mp4')
 v,a=out['streams']
 need(int(v['nb_frames'])==43200 and v['avg_frame_rate']=='24/1' and (v['width'],v['height'],v['codec_name'])==(854,480,'h264'),'Check video stream')
 need((a['sample_rate'],a['channels'],a['codec_name'])==('48000',2,'aac'),'Check audio stream')
 need(all(abs(float(x['duration'])-1800)<.045 for x in (v,a,out['format'])),'Review timing before release.')
 print('Assembly verified. Check sync, captions and sound before delivery.')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['check','plan','run','cards','assemble']);ap.add_argument('--batch',choices=['pilot','all'],default='pilot');ap.add_argument('--authorize-paid',action='store_true')
 a=ap.parse_args();check()
 if a.mode=='cards':cards()
 if a.mode=='assemble':assemble()
 if a.mode=='plan':run(a)
 if a.mode=='run':
  lock=Path('run.lock')
  with lock.open('x') as f:f.write(str(os.getpid()))
  try:run(a)
  finally:lock.unlink(missing_ok=True)
