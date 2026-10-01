#!/usr/bin/env python3
"""Captura CRJ: download oficial e extração literal, com tachados preservados."""
from html.parser import HTMLParser
from pathlib import Path
import re,json,hashlib
class Extrator(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True);self.stack=[];self.parts=[];self.lines=[]
 def flush(self):
  if not self.parts:return
  chars=[]
  for s,flag in self.parts:
   for c in s:chars.append((c,flag))
  out=[];last=False;space=False
  for c,flag in chars:
   if c.isspace():space=True;continue
   if space and out:out.append(' ')
   space=False
   if flag!=last:out.append('~~');last=flag
   out.append(c)
  if last:out.append('~~')
  t=''.join(out).strip()
  if t:self.lines.append(t)
  self.parts=[]
 def handle_starttag(self,tag,attrs):
  if tag in ('p','div','tr','h1','h2','h3','h4','li','br'):self.flush()
  if tag in ('br','meta','link','img','input','hr'):return
  style=dict(attrs).get('style','')
  struck=tag in ('strike','s','del') or bool(re.search('text-decoration[^;]*line-through',style,re.I))
  self.stack.append((tag,struck))
 def handle_endtag(self,tag):
  if tag in ('p','div','tr','h1','h2','h3','h4','li'):self.flush()
  for i in range(len(self.stack)-1,-1,-1):
   if self.stack[i][0]==tag:self.stack=self.stack[:i];break
 def handle_data(self,data):
  if any(t in ('head','script','style') for t,_ in self.stack):return
  self.parts.append((data,any(f for _,f in self.stack)))

def parse(path):
 raw=path.read_bytes()
 try:t=raw.decode('utf-8');encoding='utf-8'
 except UnicodeDecodeError:t=raw.decode('cp1252');encoding='cp1252'
 p=Extrator();p.feed(t);p.flush()
 return p.lines,encoding,hashlib.sha256(raw).hexdigest()

from pathlib import Path
import re,json,hashlib,html
import argparse,urllib.request,tempfile,concurrent.futures
from datetime import date
cli=argparse.ArgumentParser(description='Captura literal CRJ, exclusivamente Planalto')
cli.add_argument('--destino',required=True,type=Path)
cli.add_argument('--html-dir',type=Path,help='Reproduzir snapshot previamente baixado; não acessa rede')
args=cli.parse_args()
DEST=args.destino
DEST.mkdir(parents=True,exist_ok=True)
URLS={'l11101':'https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2005/lei/L11101compilado.htm','l14112':'https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14112.htm','cpc':'https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13105.htm','ctn':'https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm','l10522':'https://www.planalto.gov.br/ccivil_03/leis/2002/l10522.htm'}
URLS['mediacao']='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13140.htm'
temporary=tempfile.TemporaryDirectory(prefix='crj-')
SOURCE_DIR=args.html_dir or Path(temporary.name)
def fetch(item):
 k,u=item
 with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60) as response:
  assert response.status==200
  (SOURCE_DIR/(k+'.html')).write_bytes(response.read())
if not args.html_dir:
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:list(pool.map(fetch,URLS.items()))
SOURCES={k:parse(SOURCE_DIR/(k+'.html')) for k in URLS}
# Independent extraction proves no textual content was dropped or rewritten.
for k in URLS:
 raw=(SOURCE_DIR/(k+'.html')).read_bytes().decode(SOURCES[k][1])
 raw=re.sub(r'(?is)<(head|script|style)\b[^>]*>.*?</\1>','',raw)
 raw=re.sub(r'(?s)<!--.*?-->','',raw)
 raw=re.sub(r'(?i)</?(?:p|div|tr|h[1-6]|li|br)\b[^>]*>','\n',raw)
 expected=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',raw))).strip()
 actual=re.sub(r'\s+',' ',' '.join(SOURCES[k][0]).replace('~~','')).strip()
 assert expected==actual,(k,'Extrações independentes divergem')

PAT=re.compile(r'^(?:~~)?Art\.?\s*(\d+(?:\.\d{3})*)[ºo°]?(?:\s*-\s*([A-Z]))?(?=[.\s])')
def article(line):
 m=PAT.match(line)
 return (int(m[1].replace('.','')),m[2] or '') if m else None

def block(k,n,suffix=''):
 lines=SOURCES[k][0];starts=[i for i,l in enumerate(lines) if article(l)==(n,suffix)]
 assert starts,(k,n,suffix)
 start=starts[0]
 # Preserve historical duplicate caputs in the same article.
 end=next((i for i in range(start+1,len(lines)) if article(lines[i]) and article(lines[i])!=(n,suffix)),len(lines))
 out=lines[start:end]
 # Chapter and section headings following this article belong to the next block.
 for i,line in enumerate(out[1:],1):
  if re.match(r'^(?:CAPÍTULO|Se[cç][aã]o|Subse[cç][aã]o)',line):
   out=out[:i];break
 return out

def selected(k,lo,hi,lastsuffix=None):
 keys=[]
 for line in SOURCES[k][0]:
  a=article(line)
  if a and lo<=a[0]<=hi and (lastsuffix is None or a[0]!=hi or a[1]<=lastsuffix) and a not in keys:keys.append(a)
 return [line for n,s in keys for line in block(k,n,s)],keys

records=[]
def write(name,title,k,lines,note):
 # Explicit typographic marking of revoked placeholders in the compiled source.
 # Do not strike references to revocation of private acts or general revocation clauses.
 marked=[]
 for line in lines:
  if k=='l11101' and re.search(r'\([Rr]evogad[oa](?: pela Lei[^)]*)?\)',line) and '~~' not in line:line='~~'+line+'~~'
  marked.append(line)
 text='\n\n'.join(marked)+'\n'
 assert '\ufffd' not in text
 assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x80-\x9f]',text)
 # Whitespace-normalized literal equality before/after typographic strike conversion.
 assert re.sub(r'\s+',' ',text.replace('~~','')).strip()==re.sub(r'\s+',' ','\n'.join(lines).replace('~~','')).strip()
 _,enc,sha=SOURCES[k]
 header=f'''# {title}\n\n- **Fonte oficial:** Planalto — Presidência da República.\n- **URL:** {URLS[k]}\n- **Data da captura:** {date.today().strftime('%d/%m/%Y')}.\n- **HTTP:** 200.\n- **SHA-256 do HTML capturado:** `{sha}`.\n- **Decodificação:** {enc}, estrita; saída UTF-8.\n- **Método:** download direto por `urllib.request` (User-Agent Mozilla/5.0); extração por `html.parser.HTMLParser` (stdlib), sem reescrita por modelo. Entidades HTML decodificadas; espaços/quebras de layout normalizados; scripts, estilos e cabeçalho técnico HTML excluídos; etiquetas e links removidos, com texto das remissões preservado. Tachados HTML convertidos em `~~texto~~`. No texto compilado da Lei nº 11.101/2005, os marcadores literais `(Revogado)` / `(Revogada)` / `(Revogado pela Lei...)` e o respectivo dispositivo são adicionalmente tachados, sem alterar palavras; a página compilada não reproduz a redação anterior desses dispositivos. Nenhuma normalização Unicode NFC/NFD ou correção editorial.\n- **Escopo:** {note}\n- **Reprodução:** `python3 capturar-crj.py --destino /tmp/crj-recaptura` captura novamente as páginas oficiais; os hashes abaixo identificam o snapshot desta execução, que pode mudar na fonte.\n\n---\n\n'''
 (DEST/name).write_text(header+text,encoding='utf-8')
 keys=[]
 for line in lines:
  a=article(line)
  if a and a not in keys:keys.append(a)
 records.append({'arquivo':name,'fonte':k,'artigos':[str(n)+('-'+s if s else '') for n,s in keys],'caracteres_corpo':len(text),'paragrafos':len(lines),'tachados_paragrafos':sum('~~' in l for l in marked),'sha256_corpo':hashlib.sha256(text.encode()).hexdigest()})

lines=SOURCES['l11101'][0]
start=next(i for i,l in enumerate(lines) if l.startswith('LEI Nº 11.101'))
full=lines[start:]
if full[-1]=='*':full=full[:-1]
assert {a[0] for l in full if (a:=article(l))}==set(range(1,202))
write('lei-11101-compilada-integral.md','Lei nº 11.101/2005 — texto compilado integral','l11101',full,'Diploma integral (arts. 1º–201, inclusive artigos com letras, capítulos, assinaturas e nota do DOU). Cópia integral de referência; os anexos operacionais abaixo mantêm os recortes do briefing. Não é afirmação de auditoria de vigência externa ao Planalto.')
for name,title,lo,hi,lastsuffix,note in [
 ('lei-11101-disposicoes-comuns.md','Lei nº 11.101/2005 — disposições preliminares e comuns',1,46,None,'Arts. 1º–46 integrais, inclusive intercalares (6-A, 6-B, 6-C, 7-A, 20-A a 20-D e 45-A).'),
 ('lei-11101-recuperacao-judicial.md','Lei nº 11.101/2005 — recuperação judicial',47,72,None,'Arts. 47–72 integrais e artigos intercalares, inclusive financiamento (69-A a 69-F) e consolidação (69-G a 69-L).'),
 ('lei-11101-convolacao-falencia.md','Lei nº 11.101/2005 — convolação, falência e hipótese do art. 94',73,82,'A','Somente arts. 73–82-A e 94, cada um integral. Os arts. 83–93 e 95–160 não integram este recorte.'),
 ('lei-11101-recuperacao-extrajudicial.md','Lei nº 11.101/2005 — recuperação extrajudicial',161,167,'','Somente arts. 161–167 integrais; arts. 167-A a 167-Y excluídos deste recorte.'),
 ('lei-11101-crimes-referencia.md','Lei nº 11.101/2005 — crimes, referência',168,178,None,'Somente arts. 168–178 integrais, como referência normativa penal; arts. 179–188 excluídos deste recorte.'),
 ('lei-11101-disposicoes-finais.md','Lei nº 11.101/2005 — disposições finais e transitórias',189,201,None,'Arts. 189–201 integrais, inclusive 189-A e 193-A.')]:
 ls,keys=selected('l11101',lo,hi,lastsuffix)
 if lo==189 and ls[-1]=='*':ls=ls[:-1]
 if lo==73:ls+=block('l11101',94)
 write(name,title,'l11101',ls,note)
ls=block('l14112',5)+block('l14112',6)
# Art. 7 is followed by signatures and later promulgated provisions, not by art. 8.
ls7=block('l14112',7);ls7=ls7[:next((i for i,l in enumerate(ls7) if l.startswith('Brasília,')),len(ls7))]
write('lei-14112-transitorias.md','Lei nº 14.112/2020 — arts. 5º–7º','l14112',ls+ls7,'Somente arts. 5º–7º integrais (transição, revogações e vigência). Não inclui os artigos alteradores 1º–4º nem as partes promulgadas posteriormente.')
cpc=[]
for n in (139,300,305,313):cpc+=block('cpc',n)
p=next(l for l in block('cpc',1015) if l.startswith('Parágrafo único.'))
cpc.append(p)
write('cpc-recuperacao.md','CPC — arts. 139, 300, 305, 313 e art. 1.015, parágrafo único','cpc',cpc[:-1],'Arts. 139, 300, 305 e 313 integrais (305 incluído por adendo do coordenador). O parágrafo único do art. 1.015 está na seção literal identificada ao final; caput e incisos do art. 1.015 não foram capturados.')
f=DEST/'cpc-recuperacao.md';f.write_text(f.read_text()+'\n## Art. 1.015 — somente parágrafo único\n\n'+p+'\n',encoding='utf-8');records[-1]['artigos'].append('1015-pu');records[-1]['paragrafos']+=1
body=f.read_text().split('\n---\n\n',1)[1]
records[-1]['caracteres_corpo']=len(body)
records[-1]['sha256_corpo']=hashlib.sha256(body.encode()).hexdigest()
ls=block('ctn',155,'A')+selected('ctn',186,191,'A')[0]
write('ctn-recuperacao.md','CTN — arts. 155-A e 186–191-A','ctn',ls,'Arts. 155-A e 186–191-A integrais, inclusive o art. 191-A.')
ls=block('l10522',10,'A')+block('l10522',10,'B')+block('l10522',10,'C')
write('lei-10522-parcelamento-rj.md','Lei nº 10.522/2002 — arts. 10-A a 10-C','l10522',ls,'Arts. 10-A, 10-B e 10-C integrais, inclusive redações históricas tachadas pela própria fonte e todos os parágrafos e incisos. Não inclui o art. 10-D.')
write('lei-13140-mediacao.md','Lei nº 13.140/2015 — mediação, arts. 16 e 17','mediacao',block('mediacao',16)+block('mediacao',17),'Somente arts. 16 e 17 integrais, incluídos por adendo do coordenador como remissões dos arts. 20-A a 20-D da Lei nº 11.101/2005.')
(DEST/'manifesto-captura.json').write_text(json.dumps({'captura':date.today().isoformat(),'fontes':{k:{'url':u,'http':200,'encoding':SOURCES[k][1],'sha256_html':SOURCES[k][2],'bytes_html':(SOURCE_DIR/(k+'.html')).stat().st_size} for k,u in URLS.items()},'anexos':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(records,ensure_ascii=False,indent=2))
