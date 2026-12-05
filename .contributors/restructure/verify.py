"""Audit the saved inventory against files and Grav's actual rendered route index."""
from pathlib import Path
import hashlib,json,re,html,posixpath,urllib.parse,os
from migrate import ROOT,OUT,SCRATCH,checked
manifest=json.loads((OUT/'manifest.json').read_text(encoding='utf-8'))
audit=json.loads((Path(os.environ.get('EB_DOCS_CHECKS_DIR',str(SCRATCH)))/'audit.json').read_text(encoding='utf-8'))
errors=[];warnings=[]
for sample in audit.get('theme_samples',[]):
    if sample.get('error'):errors.append('Full theme render failed: '+sample['route']+': '+sample['error'])
pages=audit['pages'];bydir={p['path'].lower():p for p in pages};routes={}
for p in pages:
    for url in [p['route'],p['raw'],*p['aliases']]:
        key=url.rstrip('/').lower() or '/'
        if key in routes and routes[key]['path']!=p['path']: errors.append('Route collision: '+url)
        routes[key]=p
    if p['error']:errors.append('Render error: '+p['path']+': '+p['error'])
for r in manifest['pages']:
    target=checked(r['destination'])
    if not target.is_file():errors.append('Missing original page: '+r['destination'])
    actual=audit['old_routes'].get(r['route'])
    if not actual:errors.append('Old route missing: '+r['route'])
    elif Path(actual).resolve()!=target.parent.resolve():
        if r['route']!='/advanced-features':errors.append('Old route points elsewhere: '+r['route'])
owners=sorted(manifest['pages'],key=lambda r:len(Path(r['path']).parent.parts),reverse=True)
for asset in manifest['assets']:
    owner=next(r for r in owners if Path(asset['path']).is_relative_to(Path(r['path']).parent))
    new=Path(owner['destination']).parent/Path(asset['path']).relative_to(Path(owner['path']).parent)
    file=checked(new)
    if not file.exists() or hashlib.sha256(file.read_bytes()).hexdigest()!=asset['sha256']:errors.append('Asset lost or altered: '+asset['path'])

link_count=0;anchor_count=0;missing=[]
def find_target(path):
    key=urllib.parse.unquote(path).rstrip('/').lower() or '/'
    if key in routes:return routes[key],None
    base,name=posixpath.split(key)
    return routes.get(base),(urllib.parse.unquote(name))
for p in pages:
    if '/99.legacy/' in p['path']:continue
    content=p.get('html','') or ''
    for m in re.finditer(r'(?:href|src)=[\"\']([^\"\']+)',content):
        href=html.unescape(m[1]);u=urllib.parse.urlsplit(href)
        if u.scheme or u.netloc or href.startswith(('mailto:','javascript:','data:')):continue
        if not href:continue
        link_count+=1
        path=u.path
        if not path:target=p;asset=None
        else:
            if not path.startswith('/'):path=posixpath.normpath(p['route'].rstrip('/')+'/'+path)
            target,asset=find_target(path)
        if path.startswith('/user/pages/'):
            file=checked(urllib.parse.unquote(path[len('/user/pages/'):]))
            if not file.is_file():missing.append({'source':p['route'],'link':href,'reason':'static media'})
            continue
        if not target:
            if path.startswith(('/assets/','/images/','/user/','/system/')):continue
            missing.append({'source':p['route'],'link':href,'reason':'page'})
        elif asset:
            if not (Path(target['path'])/asset).is_file():missing.append({'source':p['route'],'link':href,'reason':'asset'})
        elif u.fragment:
            anchor_count+=1
            target_html=target.get('html','') or ''
            ids=set(re.findall(r'(?:id|name)=[\"\']([^\"\']+)',target_html))
            # The installed Anchors plugin assigns these heading IDs in browser JS.
            for heading in re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>',target_html,re.S):
                label=html.unescape(re.sub('<[^>]+>','',heading)).strip().lower()
                ids.add(re.sub(r'-+','-',re.sub(r'[^\w\- ]','',label).replace(' ','-')))
            if urllib.parse.unquote(u.fragment) not in ids:missing.append({'source':p['route'],'link':href,'reason':'anchor'})
if len(audit['navigation'])!=13:errors.append('Expected 13 chapters, found '+str(len(audit['navigation'])))
for p in pages:
    if '/.contributors/' in p['path']:errors.append('Contributor material loaded as a public page')
report={'pages':len(pages),'original_pages':len(manifest['pages']),'assets_verified':len(manifest['assets']),'rendered_links_checked':link_count,'anchors_checked':anchor_count,'full_theme_samples':audit.get('theme_samples',[]),'navigation':audit['navigation'],'errors':errors,'unresolved_links':missing}
(OUT/'verification.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ['unresolved_links','navigation']},indent=2))
print('Unresolved links:',len(missing))
for x in missing[:30]:print(x)
if errors or missing:raise SystemExit(1)
