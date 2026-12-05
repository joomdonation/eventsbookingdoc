"""One-time migration from the approved 5 December 2026 inventory.

Preparation reads every source page and asset before mutations. Use --apply only
with that saved inventory on the approved branch. Existing content is retained;
navigation and route changes are recorded in manifest.json and manifest.csv.
"""
from pathlib import Path
import argparse, csv, hashlib, json, re, shutil, subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).parent
SCRATCH = Path('C:/Users/HP/AppData/Local/Temp/eb-docs-restructure')
CHAPTERS = {
    '01.getting-started': 'Getting Started', '02.basic-setup': 'Core Setup',
    '03.frontend-items': 'Displaying Events', '04.payments-pricing': 'Payments & Pricing',
    '05.features': 'Features', '06.emails-messages': 'Emails & Messages',
    '07.registrants-management': 'Managing Events & Registrants',
    '08.frontend-management': 'Frontend Management', '09.integrations': 'Integrations',
    '10.scheduled-tasks': 'Scheduled Tasks & Maintenance',
    '11.troubleshootings': 'Troubleshooting', '12.faqs': 'FAQs',
    '13.developer-documentation': 'Developer Documentation',
}
FEATURES = {
    '01.registration-options': 'Registration Options',
    '02.tickets-attendance-documents': 'Tickets, Attendance & Documents',
    '03.event-content': 'Event Content', '04.users-access': 'Users & Access',
    '05.privacy-registration-protection': 'Privacy & Registration Protection',
    '06.language-wording': 'Language & Wording',
}
PLUGIN_GROUPS = {
    '01.registration-options': [1,5,6,22,23,25],
    '02.tickets-attendance-documents': [27,30],
    '03.event-content': [8,9,10,11,12,13,14],
    '04.users-access': [3,21,31,36,38],
    '05.privacy-registration-protection': [7],
}
LEGACY = {4,26,39,42,43,47}

def checked(rel):
    p = (ROOT/rel).resolve()
    if not p.is_relative_to(ROOT) or '.git' in p.relative_to(ROOT).parts:
        raise ValueError(f'Unsafe repository path: {p}')
    return p

def route(folder):
    return '/' + '/'.join(re.sub(r'^\d+\.', '', s) for s in Path(folder).parts)

def split(text):
    m = re.match(r'\A---\n(.*?)\n---(?:\n|$)(.*)\Z', text, re.S)
    if not m: raise ValueError('Missing front matter')
    return m[1], m[2]

def field(header, key, value):
    header = re.sub(r'(?m)^'+re.escape(key)+r':[^\n]*(?:\n(?:[ \t]+[^\n]*|[ \t]*$))*', '', header).strip()
    return header + '\n' + key + ':' + ('' if value.startswith('\n') else ' ') + value

def page_text(header, body):
    return '---\n' + header.strip() + '\n---\n\n' + body.replace('\r\n','\n').lstrip('\n')

def destination(p):
    old = Path(p['path']); parts = old.parts; top = parts[0]
    folder = old.parent.as_posix(); leaf = old.parent.name; n = int(leaf.split('.')[0]) if '.' in leaf and leaf.split('.')[0].isdigit() else None
    action = 'retain'
    if top == '02.basic-setup':
        if len(parts)>2 and parts[1]=='03.events' and n in [6,7,8,9]:
            folder = '07.registrants-management/20.events/'+leaf
        elif len(parts)>1 and parts[1]=='05.payment-plugins':
            folder = '04.payments-pricing/01.payment-plugins' + ('/'+'/'.join(parts[2:-1]) if len(parts)>3 else '')
        elif len(parts)>1:
            mapping={
                '06.tax-rules':'04.payments-pricing/02.tax',
                '07.eu-tax-rules':'99.legacy/02.eu-tax-rules',
                '08.coupons':'04.payments-pricing/03.discounts/01.coupons',
                '09.discount-bundles':'04.payments-pricing/03.discounts/02.discount-bundles',
                '10.emails-messages':'06.emails-messages/01.configuration',
                '11.invoice-integration':'04.payments-pricing/05.invoices/01.pdf-invoices',
                '12.enable-cancel-registration':'05.features/01.registration-options/02.customer-cancellation',
                '13.deposit-payment':'04.payments-pricing/04.deposit-payment',
                '14.waiting-list':'05.features/01.registration-options/03.waiting-list',
                '15.auto-reminder':'06.emails-messages/02.email-reminders',
                '16.newsletters-integration':'09.integrations/01.newsletters-integration',
                '17.synchronize-profile-data':'05.features/04.users-access/40.synchronize-profile-data',
                '18.enable-captcha':'05.features/05.privacy-registration-protection/01.captcha',
                '19.conversion-tracking-code':'09.integrations/06.analytics-tracking/01.conversion-tracking-code',
                '20.gdpr':'05.features/05.privacy-registration-protection/02.gdpr',
                '22.sms-reminder':'06.emails-messages/03.sms-reminders',
                '23.conditional-text':'06.emails-messages/04.conditional-text',
                '25.Translation':'05.features/06.language-wording/01.translation',
            }
            if parts[1] in mapping: folder=mapping[parts[1]]
            if parts[1]=='26.paid-add-ons': folder='99.legacy/03.basic-setup-paid-add-ons'+('/'+'/'.join(parts[2:-1]) if len(parts)>3 else '')
    elif top=='04.modules':
        folder='07.registrants-management/01.registrants/18.latest-registrants' if n==12 else '03.frontend-items/20.modules'+('/'+leaf if len(parts)>2 else '')
    elif top=='05.plugins':
        if len(parts)==2: folder='05.features/99.plugin-add-on-index'; action='replace-navigation'
        elif n in LEGACY: folder='99.legacy/01.plugins/'+leaf
        else:
            group=next((g for g,ids in PLUGIN_GROUPS.items() if n in ids),None)
            if group: folder='05.features/'+group+'/'+leaf
            elif n==2: folder='02.basic-setup/03.events/10.additional-dates'
            elif n in [15,16]: folder='03.frontend-items/21.attendee-lists/'+leaf
            elif n==17: folder='09.integrations/07.jcomments'
            elif n==18: folder='09.integrations/03.zoom-integration'
            elif n in [19,40]: folder='03.frontend-items/23.search-discovery/'+leaf
            elif n==20: folder='04.payments-pricing/03.discounts/03.coupon-generator'
            elif n==24: folder='09.integrations/02.auto-membership'
            elif n==28: folder='09.integrations/08.webhook'
            elif n==29: folder='08.frontend-management/08.additional-event-managers'
            elif n==32: folder='02.basic-setup/04.custom-fields/10.fields-assignment'
            elif n in [33,34,35,37]: folder='03.frontend-items/22.article-embedding/'+leaf
            elif n==41: folder='10.scheduled-tasks/21.actions-log'
            elif n in [44,45,46]: folder='06.emails-messages/05.notifications/'+leaf
            elif n in [48,49]: folder='09.integrations/06.analytics-tracking/'+leaf
            else: raise ValueError('Unmapped plugin '+str(old))
    elif top=='06.paid-add-ons':
        if len(parts)==2: folder='99.legacy/04.paid-add-ons'; action='compatibility-navigation'
        elif n in [47,48]: folder='09.integrations/04.calendars-spreadsheets/'+leaf
        else: folder='04.payments-pricing/05.invoices/'+leaf
    elif top=='07.registrants-management' and len(parts)>2: folder=top+'/01.registrants/'+leaf
    elif top=='09.advanced-features':
        if len(parts)==2: folder='99.legacy/05.advanced-features'; action='compatibility-navigation'
        elif n in [1,2,3,7]: folder='05.features/02.tickets-attendance-documents/'+leaf
        elif n==4: folder='99.legacy/06.eb-view-module'
        elif n==5: folder='03.frontend-items/20.modules/13.easy-view-module'
        elif n==6: folder='05.features/06.language-wording/02.multilingual'
    elif top=='11.email-tags': folder='06.emails-messages/07.email-tags'+('/'+leaf if len(parts)>2 else '')
    elif top=='12.tools': folder='10.scheduled-tasks/20.tools'
    elif top=='14.troubleshootings':
        folder=folder.replace('14.troubleshootings','11.troubleshootings',1)
        if n==17: folder='06.emails-messages/06.email-logs'
    elif top=='15.third-party-templates': folder=folder.replace(top,'99.legacy/07.third-party-templates',1)
    elif top=='16.faqs':
        folder=folder.replace(top,'12.faqs',1)
        if n in [11,12]: folder='11.troubleshootings/'+('19.' if n==11 else '20.')+leaf.split('.',1)[1]
    dest=folder+'/'+old.name
    natural=route(folder)
    # Stable references retain canonical URLs even when navigation changes.
    stable=(p['route'].startswith(('/modules','/email-tags','/registrants-management','/scheduled-tasks','/tools','/frontend-items','/faqs','/troubleshootings','/getting-started','/developer-documentation','/frontend-management')) or p['route'].startswith('/basic-setup/payment-plugins') or folder.startswith('99.legacy'))
    canonical=p['route'] if stable else natural
    if dest!=p['path'] and action=='retain': action='move'
    if folder.startswith('99.legacy') and action=='move': action='retain-historical'
    return dict(p, destination=dest, canonical=canonical, natural=natural, action=action)

def prepare():
    if (OUT/'route-map.json').exists():
        raise ValueError('Migration already applied; do not overwrite the original manifest')
    pages=json.loads((SCRATCH/'before.json').read_text(encoding='utf-8'))
    rows=[destination(p) for p in pages]
    assert len({r['destination'] for r in rows})==len(rows)
    assets=[]
    backup=SCRATCH/'baseline'
    for file in ROOT.rglob('*'):
        rel=file.relative_to(ROOT).as_posix()
        if not file.is_file() or not re.match(r'^\d+\.',rel): continue
        data=file.read_bytes()
        target=backup/rel; target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(data)
        if file.suffix.lower()!='.md': assets.append({'path':rel,'sha256':hashlib.sha256(data).hexdigest()})
    data={'branch':subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip(),'pages':rows,'assets':assets}
    (OUT/'manifest.json').write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    with (OUT/'manifest.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(['old_path','old_route','title','published','visible','new_path','canonical_route','natural_route','action'])
        for r in rows: w.writerow([r['path'],r['route'],r['header'].get('title'),r['header'].get('published','default'),r['header'].get('visible','default'),r['destination'],r['canonical'],r['natural'],r['action']])
    print(f'Prepared {len(rows)} page decisions and {len(assets)} asset hashes on {data["branch"]}')

def apply():
    data=json.loads((OUT/'manifest.json').read_text(encoding='utf-8'))
    branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip()
    if branch in ['main','master'] or branch!=data['branch']: raise ValueError('Migration requires the inventoried feature branch')
    rows=data['pages']; paths={r['path']:r for r in rows}
    # Check all original files before any mutation, including preserved user edits.
    for r in rows:
        if hashlib.sha256(checked(r['path']).read_bytes()).hexdigest()!=r['sha256']: raise ValueError('Source changed: '+r['path'])
    route_map={r['route']:r['canonical'] for r in rows}
    route_map.update({'/common-tags':'/email-tags/common-tags','/paid-add-ons':'/features/plugin-add-on-index','/advanced-features':'/features','/plugins':'/features/plugin-add-on-index'})
    def update_links(text):
        def replace(m):
            target=m.group(0)
            path=re.split(r'[?#]',target,1)[0]
            return route_map.get(path,path)+target[len(path):]
        return re.sub(r'(?<=[(\"\'])/(?:[A-Za-z0-9_.~%+-]+/)*[A-Za-z0-9_.~%+-]+(?:[?#][^\s)\"\'<>]*)?',replace,text)
    # Move files using longest owning-page directory, so each asset follows its page.
    owners=sorted(rows,key=lambda r:len(Path(r['path']).parent.parts),reverse=True)
    all_files=[]
    for file in ROOT.rglob('*'):
        rel=file.relative_to(ROOT).as_posix()
        if file.is_file() and re.match(r'^\d+\.',rel): all_files.append((file,rel))
    for file,rel in all_files:
        if rel in paths: target=checked(paths[rel]['destination'])
        else:
            owner=next((r for r in owners if Path(rel).is_relative_to(Path(r['path']).parent)),None)
            if owner is None: raise ValueError('Unowned asset '+rel)
            target=checked(str(Path(owner['destination']).parent/Path(rel).relative_to(Path(owner['path']).parent)))
        if target==file.resolve(): continue
        if target.exists(): raise ValueError('Destination exists: '+str(target))
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.move(str(checked(rel)),str(target))
    for folder in sorted((p for p in ROOT.rglob('*') if p.is_dir() and re.match(r'^\d+\.',p.relative_to(ROOT).as_posix())),key=lambda p:len(p.parts),reverse=True):
        if not any(folder.iterdir()): checked(folder.relative_to(ROOT)).rmdir()
    renames={'Invoicing Integration':'PDF Invoices','Enable Cancel Registration':'Customer Cancellation','Send Registrants':'Email a Registrant List','Setup Waiting List':'Waiting List','Setup Reminder':'Email Reminders','Use Email Logs':'Email Logs'}
    for r in rows:
        file=checked(r['destination']); header,body=split(file.read_text(encoding='utf-8-sig'))
        if r['header'].get('title') in renames: header=field(header,'title',json.dumps(renames[r['header']['title']]))
        aliases=list(r['header'].get('routes',{}).get('aliases',[]))
        if r['route']!=r['canonical']: aliases.append(r['route'])
        if r['canonical']!=r['natural'] or aliases:
            rh='\n    default: '+json.dumps(r['canonical'])
            if aliases: rh+='\n    aliases:\n'+''.join('        - '+json.dumps(a)+'\n' for a in dict.fromkeys(aliases)).rstrip()
            header=field(header,'routes',rh)
        if r['destination'].startswith('99.legacy'):
            header=field(header,'visible','false')
            header=field(header,'searchable','false')
            header=field(header,'taxonomy','{}')
        else: header=field(header,'taxonomy','\n    category: [docs]')
        if r['header'].get('redirect'):
            original=r['header']['redirect']; base=original.split('#',1)[0]
            header=field(header,'redirect',json.dumps(route_map.get(base,base)+original[len(base):]))
        body=update_links(body)
        body=re.sub(r'(?m)^### Chapter \d+\s*\n','',body)
        file.write_text(page_text(header,body),encoding='utf-8')
    # Save original chapter prose before replacing obsolete navigation.
    archive=OUT/'original-landing-pages';archive.mkdir(exist_ok=True)
    for r in rows:
        if r['path'].count('/')==1:
            (archive/(r['path'].split('/')[0]+'.txt')).write_text(r['body'],encoding='utf-8')
    (OUT/'route-map.json').write_text(json.dumps(route_map,indent=2)+'\n',encoding='utf-8')
    print('Moved pages/assets, preserved old entry routes, and updated route links.')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
    apply() if args.apply else prepare()
