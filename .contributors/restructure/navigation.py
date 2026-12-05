"""Build the approved chapter/group entry pages after the recorded migration."""
from migrate import ROOT, OUT, CHAPTERS, FEATURES, checked, split, field, page_text, route
import json, re

if (OUT/'navigation-complete.json').exists():
    raise SystemExit('Navigation migration already completed; edit maintained pages directly')

data=json.loads((OUT/'manifest.json').read_text(encoding='utf-8'))
rows=data['pages']
byold={r['path']:r for r in rows}

def read(p): return p.read_text(encoding='utf-8-sig')
def write(p,s): p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def landing(folder,title,intro,links=None,extra='',default=None,aliases=None,visible=True):
    directory=checked(folder)
    files=[p for p in directory.glob('*.md')]
    p=files[0] if files else directory/'chapter.md'
    header=split(read(p))[0] if p.exists() else 'taxonomy:\n    category: [docs]'
    header=field(header,'title',json.dumps(title))
    if default or aliases:
        val='\n    default: '+json.dumps(default or route(folder))
        if aliases: val+='\n    aliases:\n'+''.join('        - '+json.dumps(a)+'\n' for a in aliases).rstrip()
        header=field(header,'routes',val)
    if not visible: header=field(header,'visible','false');header=field(header,'searchable','false');header=field(header,'taxonomy','{}')
    body=intro+'\n'
    if links:
        body+='\n'+''.join('- ['+title+']('+url+')'+(' — '+desc if desc else '')+'\n' for title,url,desc in links)
    if extra: body+='\n'+extra.strip()+'\n'
    write(p,page_text(header,body))

def title(r):
    return split(read(checked(r['destination'])))[0].split('title:')[-1].split('\n')[0].strip().strip('\"\'')
def links_in(folder,deep=False):
    matched=[r for r in rows if (r['destination'].startswith(folder+'/') if deep else str(__import__('pathlib').Path(r['destination']).parent.parent).replace('\\','/')==folder) and not r['destination'].startswith('99.legacy') and r['header'].get('published') is not False]
    return [(title(r),r['canonical'],'') for r in matched]

# Management's existing overview is retained as the Registrants group guide.
original=checked('07.registrants-management/docs.md')
group=checked('07.registrants-management/01.registrants/docs.md')
if not group.exists():
    h,b=split(read(original));h=field(h,'title',json.dumps('Manage Registrants'));h=field(h,'routes','\n    default: /registrants-management/registrants')
    write(group,page_text(h,b))

landing('02.basic-setup','Core Setup',
    'Configure the event records and registration forms used by your site. Start with categories and locations, then configure events and the information collected from registrants. Optional features are documented separately.',
    [('Categories','/basic-setup/categories','Organize events and shared defaults.'),('Locations','/basic-setup/locations','Configure venues and map details.'),('Events','/basic-setup/events','Choose the booking workflow and configure events, recurring dates, and extra information.'),('Registration Custom Fields','/basic-setup/custom-fields','Collect billing and attendee information, including paid extras and conditional answers.'),('Countries & States','/basic-setup/countries-states','Configure address selections on registration forms.')],
    '## Before Accepting Registrations\n\nReview [essential Configuration](/getting-started/configuration) and [Emails & Messages](/emails-messages/configuration). For paid events, configure [Payments & Pricing](/payments-pricing). Then [display events on your site](/frontend-items) and complete the [Quick Setup test registration](/getting-started/quick-setup).')
landing('02.basic-setup/03.events','Events',
    'Choose how visitors book, then configure event dates, capacity, prices, and event-specific settings. Create a main [category](/basic-setup/categories) before adding an event.',links_in('02.basic-setup/03.events'),
    '## Choose How to Create Several Dates\n\nUse [Recurring Events](/basic-setup/events/recurring-events) for a repeating pattern, or [Additional Dates](/basic-setup/events/additional-dates) for dates entered individually. Both create separate event occurrences; review their guides before changing a series.\n\nFor spreadsheet imports, exports, cancellation, and emailing attendee lists, see [Event Operations](/registrants-management/events).')

landing('04.payments-pricing','Payments & Pricing',
    'Configure how you charge for registrations and which payment methods customers can use. Start with payment methods and tax, then add discounts, deposits, or invoices as needed. Free and display-only sites can skip payment setup.',
    [('Payment Plugins','/basic-setup/payment-plugins','Configure online and offline methods; open the guide for your provider.'),('Tax','/payments-pricing/tax','Choose Simple Tax or Tax Rules and review tax-inclusive pricing and EU VAT.'),('Discounts','/payments-pricing/discounts','Configure coupons, bundles, and automatically generated coupons.'),('Deposit Payment','/payments-pricing/deposit-payment','Collect part of the booking amount and the balance later.'),('Invoices','/payments-pricing/invoices','Configure PDF invoices or an electronic invoicing integration.')],
    'See [Custom Fee Fields](/basic-setup/custom-fields/custom-fee-fields) for paid extras and [Ticket Types](/features/registration-options/ticket-types) for ticket choices. Refunds, payment requests, and invoice exports are [registrant operations](/registrants-management/registrants). For payment reminders and cleanup, see [Scheduled Tasks & Maintenance](/scheduled-tasks).')
landing('04.payments-pricing/03.discounts','Discounts','Choose whether customers enter a coupon, qualify for an event bundle, or receive a coupon for a future booking.',links_in('04.payments-pricing/03.discounts'))
landing('04.payments-pricing/05.invoices','Invoices','Use the built-in PDF invoice feature for registration documents. E-Invoice and Billit provide additional electronic invoicing options and require separately installed paid add-ons.',links_in('04.payments-pricing/05.invoices'))

feature_intro={
    '01.registration-options':'Choose booking options and registration rules. Waiting-list signup and automatic promotion are separate features; configure each guide relevant to your workflow.',
    '02.tickets-attendance-documents':'Configure admission tickets, attendance recording, certificates, and printable badges. mPDF provides an alternative PDF renderer. [PDF invoices](/payments-pricing/invoices/pdf-invoices) are configured under Payments & Pricing.',
    '03.event-content':'Add supporting information to event details, such as a programme, speakers, sponsor logos, files, or maps. Each guide identifies its required plugin.',
    '04.users-access':'Configure Joomla accounts, user-group assignment, profile synchronization, and access to attendee content. For Membership Pro subscription creation, see [Auto Membership](/integrations/auto-membership).',
    '05.privacy-registration-protection':'Configure privacy acceptance, CAPTCHA, and email restrictions according to the registration forms your site uses.',
    '06.language-wording':'Change interface wording or provide translated event content, registration fields, messages, and documents on a multilingual site.',
}
for folder,name in FEATURES.items():
    full='05.features/'+folder
    extra=''
    if folder=='02.tickets-attendance-documents': extra='For access based on attendance, see [Assign Checked-in Registrants To User Groups](/features/users-access/assign-checked-in-registrants-to-user-groups). For sending or exporting documents, see [Manage Registrants](/registrants-management/registrants).'
    landing(full,name,feature_intro[folder],links_in(full),extra)
landing('05.features','Features','Choose the capabilities your events need. Each guide explains its configuration and dependencies; these features are not all prerequisites for accepting registrations.',[(name,route('05.features/'+folder),'') for folder,name in FEATURES.items()],
    'Pricing, tax, deposits, and invoices are covered in [Payments & Pricing](/payments-pricing). Reminders and notifications are covered in [Emails & Messages](/emails-messages). If you know a plugin name, use the [Plugin & Add-on Index](/features/plugin-add-on-index).',aliases=['/advanced-features'])

landing('06.emails-messages','Emails & Messages','Review the messages customers see and the emails sent to registrants and administrators before accepting registrations. Editing a message does not enable its feature or schedule delivery.',
    [('Message Configuration','/emails-messages/configuration','Edit shared messages, recipients, and event/category overrides.'),('Email Reminders','/emails-messages/email-reminders','Configure reminder timing, messages, and the sending process.'),('SMS Reminders','/emails-messages/sms-reminders','Configure a gateway, messages, and delivery.'),('Conditional Text','/emails-messages/conditional-text','Show instructions only when a condition matches.'),('Notifications','/emails-messages/notifications','Notify administrators about new/full events or failed payments.'),('Email Logs','/troubleshootings/use-email-logs','Inspect recorded messages during setup or troubleshooting.'),('Email Tag Reference','/email-tags','Find supported placeholders for each message.')],
    'If delivery fails, see [email troubleshooting](/troubleshootings/notification-email-doesnt-work). Scheduled execution is documented under [Scheduled Tasks & Maintenance](/scheduled-tasks).')
landing('06.emails-messages/05.notifications','Notifications','Enable the notifications your team needs. Each plugin has its own trigger and recipients.',links_in('06.emails-messages/05.notifications'))

landing('03.frontend-items/21.attendee-lists','Attendee Lists','Choose how to display registered attendees or waiting-list applicants. The frontend list pages and event-detail plugins are different display methods; check each guide for permissions and output.',links_in('03.frontend-items/21.attendee-lists'),
    '- [Display Registrants List](/frontend-items/display-registrants-list)\n- [Display Waiting List](/frontend-items/display-waiting-list)\n\nTo accept waiting-list applications, first configure [Waiting List](/features/registration-options/waiting-list).')
landing('03.frontend-items/22.article-embedding','Article Embedding','Display event lists, event details, registration forms, or speakers inside Joomla content that processes content plugins.',links_in('03.frontend-items/22.article-embedding'))
landing('03.frontend-items/23.search-discovery','Search & Discovery','Help visitors find events through Joomla Smart Search and describe event data to search engines.',links_in('03.frontend-items/23.search-discovery'))
display=checked('03.frontend-items/chapter.md');h,b=split(read(display));h=field(h,'title',json.dumps('Displaying Events'))
b=b.replace('# Frontend Items','# Displaying Events')
b+='\n## More Ways to Display Events\n\n- [Modules](/modules), including [Easy View](/modules/easy-view-module), display events in template positions.\n- [Article Embedding](/frontend-items/article-embedding) places Events Booking content inside articles.\n- [Attendee Lists](/frontend-items/attendee-lists) groups public registrant and waiting-list display options.\n- [Search & Discovery](/frontend-items/search-discovery) covers Smart Search and structured data.\n'
write(display,page_text(h,b))

landing('07.registrants-management','Managing Events & Registrants','Use these guides for day-to-day administrative work after configuring your events and registration workflows.',
    [('Registrants','/registrants-management/registrants','Manage bookings and payments, communicate with attendees, record attendance, and export lists and documents.'),('Events','/registrants-management/events','Import/export events, email a registrant list, or cancel an event.')])
landing('07.registrants-management/20.events','Event Operations','Import and export event records, send an attendee list to administrators, or cancel an event and notify its registrants.',links_in('07.registrants-management/20.events'))

landing('09.integrations','Integrations','Connect Events Booking with external services and other Joomla extensions. Follow the guide for the service your site uses.',
    [('Newsletters','/integrations/newsletters-integration','AcyMailing and Mailchimp.'),('Auto Membership','/integrations/auto-membership','Create Membership Pro subscriptions from event registration.'),('Zoom','/integrations/zoom-integration','Add registrants to meetings or webinars.'),('Calendars & Spreadsheets','/integrations/calendars-spreadsheets','Google Calendar and Google Sheets.'),('Analytics & Tracking','/integrations/analytics-tracking','Custom completion tracking, Google Analytics, and Meta Pixel.'),('JComments','/integrations/jcomments','Comments on event pages.'),('Webhook','/integrations/webhook','Send event and registration data to another system.')],
    'For [profile synchronization](/features/users-access/synchronize-profile-data), see Users & Access. Electronic invoicing options are grouped under [Invoices](/payments-pricing/invoices). Use the [Plugin & Add-on Index](/features/plugin-add-on-index) to look up an installed plugin by name.')
landing('09.integrations/04.calendars-spreadsheets','Calendars & Spreadsheets','Synchronize event information with Google Calendar or registrant information with Google Sheets. These guides cover separately purchased add-ons.',links_in('09.integrations/04.calendars-spreadsheets'))
landing('09.integrations/06.analytics-tracking','Analytics & Tracking','Choose whether you need completion-page tracking or a dedicated purchase integration. Check each guide for its trigger and payment-status limitations.',links_in('09.integrations/06.analytics-tracking'))

# Keep task setup/reference content; group links without adding route levels.
tasks=[r for r in rows if r['path'].startswith('10.scheduled-tasks/') and r['path'].count('/')>1 and r['header'].get('published') is not False]
groups=[('Reminders & Payments',[2,3,5,6,14,15]),('Reports',[4]),('Cleanup',[7,8,9,10,11,12,13])]
extra=''
for name,ids in groups:
    extra+='## '+name+'\n\n'
    for r in tasks:
        if int(r['path'].split('/')[1].split('.')[0]) in ids: extra+='- ['+title(r)+']('+r['canonical']+')\n'
    extra+='\n'
extra+='## Administrator Tools & Audit\n\n- [Tools](/tools) — database/schema checks, URL maintenance, exports, and PDF/font utilities.\n- [Actions Log](/scheduled-tasks/actions-log) — record administrative actions in Joomla.\n\nFeature guides explain [email reminders](/emails-messages/email-reminders), [SMS reminders](/emails-messages/sms-reminders), and [deposits](/payments-pricing/deposit-payment). Their task references document execution and task-specific parameters. Historical system-plugin instructions are available through the [Plugin & Add-on Index](/features/plugin-add-on-index#historical-guides).'
oldtask=byold['10.scheduled-tasks/docs.md']['body']
landing('10.scheduled-tasks','Scheduled Tasks & Maintenance',oldtask.strip(),extra=extra)

# Existing support/reference introductions remain; update titles and add pointers.
trouble=checked('11.troubleshootings/chapter.md');h,b=split(read(trouble));h=field(h,'title',json.dumps('Troubleshooting'))
b+='\n## Related Checks\n\nUse [Email Logs](/troubleshootings/use-email-logs) to inspect messages. For file-deletion or template issues, see [Fix Error Deleting Inaccessible File](/faqs/fix-error-deleting-inaccessible-file) and [Conflict With Helix Template Framework](/faqs/conflict-with-helix-template-framework).'
write(trouble,page_text(h,b))

# Unpublished compatibility branches remain unpublished; shared entry routes redirect directly.
for path,target in [('99.legacy/04.paid-add-ons/chapter.md','/features/plugin-add-on-index'),('99.legacy/05.advanced-features/chapter.md','/features')]:
    p=checked(path);h,b=split(read(p));h=field(h,'redirect',json.dumps(target));write(p,page_text(h,'See the [maintained guide]('+target+').\n'))
# /advanced-features is an alias of Features; do not register that path twice.
p=checked('99.legacy/05.advanced-features/chapter.md');h,b=split(read(p));h=field(h,'routes','\n    default: /legacy/advanced-features');write(p,page_text(h,b))
landing('99.legacy','Historical Guides','Older instructions and compatibility material are retained for existing links. Use the current guide navigation for new installations.',visible=False)
landing('99.legacy/01.plugins','Historical Plugin Guides','These pages describe older or removed plugins. Check the replacement information before using them.',visible=False)

# The shared index uses exact names where the current guide supplies one.
def plugin_name(r):
    text=r['body']
    names=re.findall(r'\*\*((?:Events Booking|Content|System|User|Smart Search|Action Log|Search)[^*\n]{1,90})\*\*',text)
    return next((n for n in names if ' - ' in n),str(r['header'].get('title',''))).replace('|','\\|')
index='| Plugin or add-on | Type | Setup guide |\n| --- | --- | --- |\n'
for r in rows:
    top=r['path'].split('/')[0]
    if top not in ['05.plugins','06.paid-add-ons'] or r['path'].count('/')<2 or r['destination'].startswith('99.legacy'):continue
    kind='Paid add-on' if top=='06.paid-add-ons' else 'Joomla plugin'
    index+='| '+plugin_name(r)+' | '+kind+' | ['+title(r)+']('+r['canonical']+') |\n'
index+='\n## Payment Plugins\n\n[Payment Plugins](/basic-setup/payment-plugins) documents shared configuration and installation. Choose the guide for your payment method:\n\n'
for r in rows:
    if r['path'].startswith('02.basic-setup/05.payment-plugins/') and r['path'].count('/')==3:index+='- ['+title(r)+']('+r['canonical']+')\n'
index+='\n## Historical Guides\n\nThese instructions concern older plugins or modules. Use the replacement information in each guide before configuring a current site. Some old pages retain their previous unpublished state.\n\n'
for r in rows:
    if r['path'].startswith('05.plugins/') and r['destination'].startswith('99.legacy'):
        if r['header'].get('published') is False: continue
        index+='- ['+str(r['header']['title'])+']('+r['canonical']+')\n'
index+='- [Older EB View Module](/advanced-features/eb-view-module)\n'
landing('05.features/99.plugin-add-on-index','Plugin & Add-on Index','Look up a plugin by name and open its maintained setup guide. Joomla plugins are configured under System -> Plugins; Events Booking payment plugins use the extension’s Payment Plugins screen. Installation and purchase requirements are stated in the individual guides.',extra=index,aliases=['/plugins'])

# Ensure the first-registration journey links directly to shared message setup.
p=checked('01.getting-started/05.quick-setup/docs.md');h,b=split(read(p));b=b.replace('and email messages are correct.','and [email messages](/emails-messages/configuration) are correct.');write(p,page_text(h,b))
p=checked('01.getting-started/01.introduction/docs.md');h,b=split(read(p));b+='\n## Find Your Next Guide\n\n- [Core Setup](/basic-setup) — event records and registration forms.\n- [Displaying Events](/frontend-items) — calendars, menu pages, modules, and article embedding.\n- [Payments & Pricing](/payments-pricing) — payment methods, tax, discounts, deposits, and invoices.\n- [Features](/features) — booking options, tickets, attendance, event content, accounts, privacy, and languages.\n- [Emails & Messages](/emails-messages) — messages, reminders, notifications, and supported tags.\n';write(p,page_text(h,b))

# Hidden contributor storage is excluded by Grav's verified ignore_hidden setting.
for name in ['RESTRUCTURING_PLAN.md','RESTRUCTURING_PLAN_revised.md','RESTRUCTURING_PLAN_WHAT_CHANGES.md']:
    source=checked(name)
    if source.exists(): source.rename(checked('.contributors/restructure/'+name))
plan=OUT/'RESTRUCTURING_PLAN.md';text=read(plan)
text=text.replace('Status: **Draft for owner review - not approved for implementation**','Status: **Approved by the owner; implementation in progress on branch `restructure`**')
text=text.replace('Status: **Draft for owner review — not approved for implementation**','Status: **Approved by the owner; implementation in progress on branch `restructure`**')
text+='\n## Implementation checkpoint\n\nThe owner approved implementation on 5 December 2026. Work is on branch `restructure`. The exhaustive manifest is saved beside this plan. Pages and assets have been regrouped; route and rendering checks are in progress. Planning materials now live in the tracked, hidden `.contributors/restructure` directory, which the installed Grav configuration excludes through `pages.ignore_hidden`. No commit or publication has been performed.\n'
write(plan,text)
print('Built chapter/group navigation and plugin index; updated first-use links; moved plans to hidden contributor storage.')
