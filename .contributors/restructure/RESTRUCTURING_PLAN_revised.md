# Documentation restructuring plan (revised)

Status: **Revised draft for owner review — not approved for implementation**

Prepared: 5 December 2026

Based on: `RESTRUCTURING_PLAN.md` (original draft, unchanged). Differences are listed in `RESTRUCTURING_PLAN_WHAT_CHANGES.md`.

Documentation target: Events Booking 5.12.0

This is an internal contributor document. Do not include it in public Grav navigation or published documentation. It records a proposed organization; it does not authorize moving pages, changing routes, deleting content, or rewriting guides.

## Purpose

Organize the guide in the order an experienced Joomla administrator sets up and then runs Events Booking:

1. How do I install the extension and complete a first registration?
2. What records and forms must every site configure?
3. How do I take payments and set prices, tax, discounts, and invoices?
4. What do registrants and administrators receive by email or SMS, and when?
5. How do I display events on my website?
6. Which optional features fit my events, and how do I enable them?
7. How do I manage events, registrants, payments, and attendance day to day?
8. How do I delegate management, connect external services, and automate maintenance?

Preserve the improvements already made to individual pages. Restructuring changes organization, navigation, links, and chapter introductions. It is not a general rewrite. New content identified below is scheduled after the migration.

## Findings from the structure review

The current guide has 16 top-level chapters and about 280 Markdown pages. Its organization mixes setup order, administrator tasks, and implementation types (modules, plugins, paid add-ons).

- **Basic Setup mixes required and optional topics.** About eight pages are needed for a working site; about fifteen are optional features (invoices, deposits, customer cancellation, waiting lists, reminders, SMS, GDPR, newsletters, conversion tracking). Readers cannot tell which are prerequisites.
- **Pages are grouped by implementation, not purpose.** Ticket types, speakers, waiting-list promotion, user-group assignment, and Zoom are all under Plugins. The 5.12.0 administrator menu itself lists Ticket Types, Speakers, Sponsors, and Agendas under **Setup**.
- **Advanced Features contains ordinary capabilities** (PDF tickets, QR check-in, certificates, name badges, multilingual) in chapter 9.
- **Display methods are split across four chapters:** Frontend Items, Modules, content plugins in Plugins, and Easy View in Advanced Features.
- **Payment and pricing topics are scattered.** Payment methods, tax, coupons, discount bundles, deposits, and invoices are in Basic Setup; Coupon Generator and payment notifications are in Plugins; E-Invoice and Billit are in Paid Add-ons; deposit and offline-payment automation are in Scheduled Tasks.
- **The same workflow is documented in several places.** Send Reminder Emails (scheduled task, 1,077 words) overlaps Setup Reminder (841 words); Send SMS Reminders (1,086 words) overlaps SMS Reminders (978 words). Waiting-list material is in Basic Setup, Frontend Items, and Plugins.
- **Event setup contains operational tasks:** importing/exporting events, emailing registrant lists, and cancelling events.
- **No guide explains the registration types.** Group registration and the shopping cart are referenced in about 50 and 44 pages respectively, but are explained only within Basic Concept and Configuration.
- **Compatibility and obsolete material:** `02.basic-setup/26.paid-add-ons` (unpublished, eight redirects), `15.third-party-templates` (unpublished, contains troubleshooting copies), the hidden EU Tax Rules page (still linked from the Basic Setup landing page), unpublished plugin pages, and the deprecated EB View Module guide.
- **Troubleshooting duplicates:** Update Does Not Work and Update Not Working; Invoice Logo Not Shown and Black Border in Logo Invoice cover related invoice-logo problems.
- **FAQs mix** purchasing/licensing questions, feature comparisons, configuration recipes, and troubleshooting.
- **One existing link is broken:** a link to `/common-tags` has no matching route (the page is `/email-tags/common-tags`).

These are findings about repository content and hierarchy. Live Grav visibility, URL handling, and redirect behavior have not been validated. This review did not re-verify every guide's technical claims against source.

## Proposed chapter order

Proposed folder names are tentative and show the intended public slug. Final names are fixed in the migration manifest.

| Order | Chapter | Proposed folder | Scope |
| --- | --- | --- | --- |
| 1 | Getting Started | `01.getting-started` | Introduction, requirements, installation and upgrades, essential configuration, Quick Setup, getting help (including licensing questions). |
| 2 | Core Setup | `02.core-setup` | Categories, locations, events (including recurring events and additional dates), registration forms, countries and states. |
| 3 | Payments & Pricing | `03.payments-pricing` | Payment methods and provider guides, tax, coupons, discount bundles, deposits, PDF and electronic invoices. |
| 4 | Emails & Notifications | `04.emails-notifications` | Messages, recipients, email and SMS reminders, conditional text, notification plugins, email logs, email tag reference. |
| 5 | Displaying Events | `05.displaying-events` | Menu pages, site modules, Easy View, article embedding, attendee lists, search and structured data. |
| 6 | Features | `06.features` | Registration options; tickets, attendance and documents; event content; users and access; privacy and spam protection; language. |
| 7 | Managing Events & Registrants | `07.managing` | Administrator operations on registrants and events: payments, refunds, communication, attendance, imports, exports, document downloads. |
| 8 | Frontend Management | `08.frontend-management` | Permissions, event/location submission, organizer management of registrants, additional event managers. |
| 9 | Integrations | `09.integrations` | External services and other extensions: newsletters, Membership Pro, Zoom, Google Calendar/Sheets, webhooks, analytics, JComments. |
| 10 | Automation & Maintenance | `10.automation-maintenance` | Scheduled task reference, administrator tools, action logging. |
| 11 | Troubleshooting | `11.troubleshooting` | Symptom-based help for payments, email, updates, maps, PDFs, imports, and display problems. |
| 12 | FAQs | `12.faqs` | Feature comparisons and short answers that link to maintained guides. |
| 13 | Developer Documentation | `13.developer-documentation` | Layout customization, plugin and payment plugin development, code overrides. |

Chapters 1–5 follow the order in which a new site is set up. Chapters 6–10 are entered by need; they are not prerequisites for accepting registrations. Chapters 11–13 are support and reference.

## Chapter contents and page placement

Each existing guide gets one primary home. Related chapters link to it rather than keep copies. "Current" gives the current folder relative to the repository root.

### 1. Getting Started

| Page | Current | Notes |
| --- | --- | --- |
| Introduction | `01.getting-started/01.introduction` | Update the **Features You Can Add as Needed** table to map onto the new chapters. |
| Requirements | `01.getting-started/02.requirements` | |
| Installation & Upgrade | `01.getting-started/03.installation` | |
| Configuration | `01.getting-started/04.configuration` | Remains the essential-settings guide, not a full reference. Feature-specific settings stay documented in feature guides. |
| Quick Setup | `01.getting-started/05.quick-setup` | Preserve uncommitted work in progress. Add a short "next steps by goal" pointer to chapters 3–6. |
| Getting Help | `01.getting-started/06.getting-help` | Absorb licensing/purchase FAQs (see FAQs). |

### 2. Core Setup

| Group | Page | Current |
| --- | --- | --- |
| — | Categories | `02.basic-setup/01.categories` |
| — | Locations | `02.basic-setup/02.locations` |
| Events | Basic Concept | `02.basic-setup/03.events/01.basic-concept` |
| Events | Add New Event | `02.basic-setup/03.events/02.add-new-event` |
| Events | Recurring Events | `02.basic-setup/03.events/03.recurring-events` |
| Events | Additional Dates | `05.plugins/02.additional-dates` |
| Events | Event Custom Fields | `02.basic-setup/03.events/04.event-custom-fields` |
| Events | Customize Event Form | `02.basic-setup/03.events/05.customize-event-form` |
| Registration Forms | Custom Fields (landing) and all nine child guides | `02.basic-setup/04.custom-fields` |
| Registration Forms | Fields Assignment plugin | `05.plugins/32.fields-assignment` |
| Registration Forms | Countries & States | `02.basic-setup/21.countries-states` |

- Recurring Events and Additional Dates stay with event creation. Recurring settings are a tab of the event form, and both answer "how do I create events on several dates?".
- Keep the custom fields subtree together. Payments & Pricing links to Custom Fee Fields and Custom Field Quantity rather than duplicating them.
- The developer-only part of server-side validation may later move to Developer Documentation in a separate content change.
- Core Setup links forward to Payments & Pricing and Emails & Notifications; it does not copy their instructions.
- **New content after migration:** a guide to registration types (individual, group, shopping cart). See [New content](#new-content-after-migration).

### 3. Payments & Pricing

| Group | Page | Current | Notes |
| --- | --- | --- | --- |
| Payment Methods | Payment Plugins (landing) and 15 provider guides | `02.basic-setup/05.payment-plugins` | Keep "payment plugin" distinct from Joomla plugins. The extension source links to the PayPal guide (see URL decisions). |
| — | Tax | `02.basic-setup/06.tax-rules` | Includes Simple Tax, Tax Rules, and EU VAT. |
| Discounts | Coupons | `02.basic-setup/08.coupons` | Preserve import/export and assignment guidance. |
| Discounts | Coupon Generator | `05.plugins/20.coupon-generator` | Cross-link from Coupons. |
| Discounts | Discount Bundles | `02.basic-setup/09.discount-bundles` | Keep cart and single-event distinctions. |
| — | Deposit Payment | `02.basic-setup/13.deposit-payment` | Link to Request Payment, remaining-payment messages, and the Deposit Payment Reminder task. |
| Invoices | PDF Invoices (was Invoicing Integration) | `02.basic-setup/11.invoice-integration` | Link to Conditional Text and mPDF. |
| Invoices | Events Booking - E-Invoice (paid add-on) | `06.paid-add-ons/49.events-booking-einvoice` | Mark as paid add-on on the page. |
| Invoices | Events Booking - Billit (paid add-on) | `06.paid-add-ons/50.events-booking-billit` | Mark as paid add-on on the page. |

The chapter landing page should give a short decision sequence: choose payment methods, decide tax and whether prices include tax, then add discounts, deposits, and invoices as needed. Link to operations kept in Managing (Refund Registration, Request Payment, Export Invoices) and to the Offline Payment Handle task.

### 4. Emails & Notifications

| Group | Page | Current | Notes |
| --- | --- | --- | --- |
| — | Emails & Messages | `02.basic-setup/10.emails-messages` | Primary guide for messages, recipients, and event overrides. |
| Reminders | Email Reminders (was Setup Reminder) | `02.basic-setup/15.auto-reminder` | Owns the workflow; the task page is reference only. |
| Reminders | SMS Reminders | `02.basic-setup/22.sms-reminder` | Owns the workflow; the task page is reference only. |
| — | Conditional Text | `02.basic-setup/23.conditional-text` | Link from PDF Invoices. |
| Notification Plugins | New Events Notification | `05.plugins/44.new-events-notification` | |
| Notification Plugins | Full Event Notification | `05.plugins/45.full-event-notification` | |
| Notification Plugins | Failure Payment Notification | `05.plugins/46.failure-payment-notification` | Cross-link from Payments & Pricing. |
| — | Email Logs (was Use Email Logs) | `14.troubleshootings/17.use-email-logs` | Logs are a feature, not only a fix. Link from Notification Email Doesn't Work. |
| Email Tag Reference | Email Tags landing and all 16 tag pages | `11.email-tags` | Preserve message-specific tag scopes. |

This chapter comes directly after setup because Getting Started and the setup landing page tell administrators to review messages before accepting registrations.

### 5. Displaying Events

| Group | Page | Current |
| --- | --- | --- |
| Menu Pages | Landing (menu item routing) and the 8 menu-type guides from Categories to Registration History | `03.frontend-items/01`–`08` |
| Attendee Lists | Display Registrants List | `03.frontend-items/09.display-registrants-list` |
| Attendee Lists | Display Waiting List | `03.frontend-items/10.display-waiting-list` |
| Attendee Lists | Registrant List plugin | `05.plugins/15.registrants-list` |
| Attendee Lists | Waiting List plugin | `05.plugins/16.waiting-list` |
| Modules | Modules landing and 11 site modules | `04.modules` (except Latest Registrants) |
| Modules | Easy View Module | `09.advanced-features/05.easy-view-module` |
| Article Embedding | Content - Category, Content - Event, Content - Registration Form, Content Speakers | `05.plugins/33`–`35`, `37` |
| Search & Discovery | Smart Search, Google Structured Data | `05.plugins/40.smart-search`, `05.plugins/19.google-structured-data` |

The Attendee Lists group explains the different display methods (menu item, event property, bottom of event details, plugin) once, without duplicating setup.

### 6. Features

Groups are real subfolders with short landing pages (see [Navigation and URL decisions](#navigation-and-url-decisions)). Group labels are documentation labels, not Joomla UI labels.

| Group | Pages | Current |
| --- | --- | --- |
| Registration Options | Ticket Types | `05.plugins/01.ticket-types` |
| | Waiting List (was Setup Waiting List) | `02.basic-setup/14.waiting-list` |
| | Move Registrants (waiting-list promotion) | `05.plugins/25.move-registrants` |
| | Customer Cancellation (was Enable Cancel Registration) | `02.basic-setup/12.enable-cancel-registration` |
| | Prevent Overlap Registration | `05.plugins/05.prevent-overlap-registration` |
| | Event Dependencies | `05.plugins/06.event-dependencies` |
| | Auto Registration | `05.plugins/23.auto-registration` |
| | Auto Group Members | `05.plugins/22.auto-group-members` |
| Tickets, Attendance & Documents | Tickets PDF | `09.advanced-features/01.tickets-pdf` |
| | Check-in Registrants using QRCODE | `09.advanced-features/02.check-in-registrants` |
| | Checked In Notification | `05.plugins/30.checked-in-notification` |
| | Certificates | `09.advanced-features/03.certificates` |
| | Name Badge | `09.advanced-features/07.name-badge` |
| | MPDF | `05.plugins/27.mpdf` |
| Event Content | Speakers, Agendas, Sponsors, Gallery, Attachments, Related Events, Map | `05.plugins/08`–`14` |
| Users & Access | Joomla Groups Integration | `05.plugins/03.joomla-groups-integration` |
| | Assign Checked-in Registrants To User Groups | `05.plugins/31.assign-checked-in-registrants-to-user-groups` |
| | Group Member Account | `05.plugins/21.group-member-account` |
| | Content Restriction | `05.plugins/36.content-restriction` |
| | Synchronize Profile Data | `02.basic-setup/17.synchronize-profile-data` |
| | User - Events Booking | `05.plugins/38.user-events-booking` |
| Privacy & Spam Protection | Enable Captcha, Emails Restriction, GDPR | `02.basic-setup/18.enable-captcha`, `05.plugins/07.emails-restriction`, `02.basic-setup/20.gdpr` |
| Language | Translation, Multilingual | `02.basic-setup/25.Translation`, `09.advanced-features/06.multilingual` |
| — | Plugin & Add-on Index (new page) | — |

Preserve these distinctions:

- Ticket Types configures what people book; Tickets PDF generates admission documents.
- Waiting-list signup, displaying a waiting list, notifying applicants, and automatically promoting applicants are related but separate capabilities.
- Customer cancellation, administrator cancellation of a registration, and cancelling an entire event are different workflows.
- Name badges are not another PDF ticket format; preserve their printing guidance.
- Editing interface wording (Translation) and configuring a multilingual site are separate guides in the same group.
- The two user-group plugins (assignment on registration, assignment on check-in) stay together and link to each other.

**Plugin & Add-on Index.** One compact table of every current Joomla plugin and paid add-on: exact plugin name, plugin type, what it does, and a link to its maintained guide in any chapter. It is the entry point for an administrator who finds a plugin in **System -> Plugins** and wants its documentation. It replaces the separate Plugins and Paid Add-ons chapter landing pages. Paid add-ons are also marked on their own pages.

### 7. Managing Events & Registrants

| Group | Page | Current | Notes |
| --- | --- | --- | --- |
| Registrants | Manage Registrants (landing) and all 15 child guides | `07.registrants-management` | |
| Registrants | Latest Registrants (administrator module) | `04.modules/12.latest-registrants` | |
| Events | Export Events | `02.basic-setup/03.events/06.export-events` | Preserve downloads. |
| Events | Import Events | `02.basic-setup/03.events/07.import-events` | Preserve templates. |
| Events | Email a Registrant List (was Send Registrants) | `02.basic-setup/03.events/08.send-registrants` | Link to the Email Registrants List task. |
| Events | Cancel Event | `02.basic-setup/03.events/09.cancel-event` | Keep separate from registration cancellation. |

Optionally regroup the 15 registrant guides on the landing page as Payments (refund, request payment), Communication (mass mail, resend), Attendance (check-in, certificates), and Exports. Folder order can stay.

### 8. Frontend Management

| Page | Current |
| --- | --- |
| Landing and all 7 guides | `08.frontend-management` |
| Additional Event Managers | `05.plugins/29.additional-event-managers` |

### 9. Integrations

Only external services or other Joomla extensions. Features that work entirely inside Events Booking and Joomla core belong in Features.

| Group | Page | Current | Notes |
| --- | --- | --- | --- |
| Marketing & Newsletters | Newsletter Integration | `02.basic-setup/16.newsletters-integration` | AcyMailing, Mailchimp. |
| Accounts & Memberships | Auto Membership | `05.plugins/24.auto-membership` | Membership Pro. |
| Online Events | Zoom Integration | `05.plugins/18.zoom-integration` | |
| Calendars & Spreadsheets | Events Booking - Google Calendar (paid add-on) | `06.paid-add-ons/47.events-booking-google-calendar` | |
| | Events Booking - Google Spreadsheet (paid add-on) | `06.paid-add-ons/48.events-booking-google-spreadsheet` | |
| Analytics & Tracking | Conversion Tracking Code | `02.basic-setup/19.conversion-tracking-code` | |
| | Google Analytics Purchase, Meta Pixel Purchase | `05.plugins/48`, `05.plugins/49` | |
| Data Exchange | Webhook | `05.plugins/28.webhook` | Link developer payload details from Developer Documentation. |
| Comments | Jcomments | `05.plugins/17.jcomments` | |

E-Invoice and Billit are invoicing integrations but live under Payments & Pricing / Invoices, where administrators look for invoice options. The Integrations landing page links to them.

### 10. Automation & Maintenance

| Group | Page | Current |
| --- | --- | --- |
| — | Scheduled Tasks (landing: Joomla scheduler setup) | `10.scheduled-tasks/docs.md` |
| Reminders & Payments | Send Reminder Emails, Send SMS Reminders, Deposit Payment Reminder, Offline Payment Handle, Incomplete Payment Registrations Notification, Delete Incomplete Payment Registrations | `10.scheduled-tasks/14`, `15`, `03`, `02`, `06`, `05` |
| Reports | Email Registrants List | `10.scheduled-tasks/04` |
| Cleanup | Clean Emails Log, Delete Old PDF Invoices/Tickets/Certificates, Delete Old QRCODEs, Delete Past Events Index, Delete Orphan Files | `10.scheduled-tasks/07`–`13` |
| — | Tools | `12.tools` |
| — | Actions Log | `05.plugins/41.actions-log` |

Task pages are parameter references. Each workflow is explained in its feature guide (for example, Email Reminders owns the reminder workflow; Send Reminder Emails documents the task parameters and links back). Remove the duplicated workflow text from task pages in the deduplication pass.

### 11. Troubleshooting

Retain all current pages except Use Email Logs (moved to Emails & Notifications; keep a link). Group the landing page by subsystem: Email, Payments, Updates & Database, PDFs & Invoices, Maps, Import/Export, Display & Templates, Links.

Also receives from FAQs: Fix Error Deleting Inaccessible File, Conflict With Helix Template Framework.

### 12. FAQs

Keep comparisons and short answers only: PayPal vs PayPal Pro, Stripe vs Stripe Checkout. Other FAQ pages move or merge (see [Duplicates and merges](#duplicates-and-merges)).

If too few pages remain, FAQs can become a section of Getting Help instead of a chapter. Owner decision.

### 13. Developer Documentation

Retain the four current guides. Later candidates: developer-only server-side validation content, webhook payload details.

## Compatibility and historical material

None of these enter current navigation. Their old URLs keep working.

| Material | Treatment |
| --- | --- |
| `02.basic-setup/26.paid-add-ons` (8 redirects) | Retarget each redirect straight to the final destination (no chains), or replace with site-level redirects. |
| `02.basic-setup/07.eu-tax-rules` | Redirect to Tax `#eu-vat-setup`. Remove the link from the setup landing page. |
| `15.third-party-templates` | Keep unpublished during migration. Compare each child with its Troubleshooting counterpart; redirect identical copies, keep any unique content in the maintained page. Owner decides whether to delete the branch afterwards. |
| `05.plugins/04.checked-in-user-groups` | Redirect to Assign Checked-in Registrants To User Groups. |
| `05.plugins/39.search` (old Search plugin) | Keep unpublished; redirect to Smart Search. |
| `05.plugins/26.offline-payment-handle`, `42`, `43`, `47` (removed system plugins) | Redirect to the corresponding scheduled task page. Keep the "removed in 5.0.7" mapping table on the Scheduled Tasks landing page. |
| `09.advanced-features/04.eb-view-module` (deprecated) | Keep reachable from Easy View's "Older View module" section; do not list in navigation. |
| `10.scheduled-tasks/01.events-booking-house-keeping` (unpublished) | Keep unpublished; owner decides whether it is historical. |

## Separate configuration from operations

| Feature configuration (Features / Payments) | Administrative operation (Managing) |
| --- | --- |
| Customer Cancellation | Cancel Registrations |
| Certificates | Send / Download Certificates |
| PDF Invoices | Export Invoices |
| Tickets PDF, check-in scanning setup | Export Tickets, manual Check-in/Checkout |
| Deposit Payment | Request Payment |
| Online payment methods | Refund Registration |
| Emails & Messages | Mass Mail, Resend Emails |

Use short reciprocal links. Keep one maintained explanation of each procedure.

## Duplicates and merges

Compare content before merging. Merge into the named primary page, then redirect the other route.

| Pages | Action |
| --- | --- |
| Send Reminder Emails task ↔ Email Reminders | Workflow in Email Reminders; parameters in the task page. |
| Send SMS Reminders task ↔ SMS Reminders | Workflow in SMS Reminders; parameters in the task page. |
| Update Does Not Work ↔ Update Not Working | Merge into one update troubleshooting page. |
| Invoice Logo Not Shown ↔ Black Border in Logo Invoice | Candidate merge into one invoice-logo page. |
| FAQ: Do I have to pay every year?, Multiple websites, Support and update period, Trial version, Demo site backend | Merge into Getting Help (licensing section). |
| FAQ: 24-hour date format | Merge into Configuration (Date Time Format). |
| FAQ: Event Without Specific Date | Merge into Add New Event. |
| FAQ: Create Confirm Email Field | Merge into Custom Fields (Add New Custom Field). |
| FAQ: Event With Multiple Ticket Types | Merge into Ticket Types. |
| FAQ: Disable Certain Email | Merge into Emails & Messages. |
| FAQ: Fix Error Deleting Inaccessible File, Conflict With Helix | Move to Troubleshooting. |
| Troubleshooting: Fix Twitter Icon Alignment, Solution For Black Template | Owner to confirm they still apply to 5.12.0; otherwise mark historical. |

Merges are content changes. Do them in a separate pass after the mechanical move, so moves stay reviewable.

## New content after migration

Not part of the move. List here so the new structure has a place for it.

1. **Registration types: individual, group, and shopping cart** (Core Setup / Events). Explain how each type affects forms, fees, capacity, billing and member records, and which settings enable it. Alternatively expand Basic Concept; owner decision.
2. **Chapter and group landing pages** for the new chapters and Features groups: scope and links only.
3. **Plugin & Add-on Index** (Features).
4. Optional: review whether the administrator menu items **Themes**, **Export Templates**, **Mass Mail Templates**, and **Share Translation** need more than their current mentions inside other pages.

## Navigation and URL decisions

These affect every public URL, so decide them before writing the migration manifest.

### Features groups as folders

About 40 pages in one flat Features sidebar is too long to scan. Recommendation: real group folders with a landing page, giving URLs such as `/features/registration-options/waiting-list`. Alternative: flat folder with groups only on the landing page (shorter URLs, long sidebar).

### Redirect mechanism

- Almost every page route changes. About 670 internal links use absolute routes (261 of them to `/basic-setup/...`); all must be updated.
- The extension source links to `https://eventbookingdoc.joomservices.com/basic-setup/payment-plugins/paypal#use-paypal-with-none-supported-currency`. Its redirect must work and keep the `#use-paypal-with-none-supported-currency` anchor on the destination page.
- Old URLs also exist in forum posts, support tickets, and search results.
- Options:
  - **Site-level redirects** in the live site's Grav configuration (for example `redirects` in `user/config/site.yaml`, which supports patterns). Fewer files, one place to maintain, but the configuration is not in this repository; confirm who can edit and deploy it.
  - **Redirect stub pages** (the pattern already used in `02.basic-setup/26.paid-add-ons`). Stays inside this repository, but adds roughly 150 stub folders that must remain unpublished from navigation.
- Test the chosen mechanism on a few routes (including the PayPal anchor) before moving pages in bulk.

### Other

- Update the manual `### Chapter N` headings in chapter landing pages.
- Fix the broken `/common-tags` link during the link update.
- Confirm on the live installation whether unpublished parents hide their children.

## Review decisions before implementation

1. Is the 13-chapter order appropriate, in particular Payments & Pricing (3) and Emails & Notifications (4) before Displaying Events?
2. Are the six Features groups clear?
3. Should Features groups be real folders (recommended) or headings only?
4. Should Recurring Events and Additional Dates stay in Core Setup / Events (recommended)?
5. Is Integrations limited to external services, with user-group and access plugins in Features / Users & Access, acceptable?
6. Where should the Plugin & Add-on Index live? Recommended: last page of Features.
7. Which redirect mechanism: site-level configuration or stub pages?
8. Should FAQs remain a chapter after merges, or become part of Getting Help?
9. Should the registration types guide be a new page or an expansion of Basic Concept?
10. Are the title changes acceptable?
    - Frontend Items -> Displaying Events
    - Basic Setup -> Core Setup (with optional topics moved out)
    - Advanced Features -> distributed into Features
    - Scheduled Tasks -> Automation & Maintenance
    - Troubleshootings -> Troubleshooting
    - Invoicing Integration -> PDF Invoices
    - Enable Cancel Registration -> Customer Cancellation
    - Setup Waiting List -> Waiting List
    - Setup Reminder -> Email Reminders
    - Send Registrants -> Email a Registrant List
    - Use Email Logs -> Email Logs

## Migration sequence after approval

### 1. Create an exhaustive migration manifest

- Refresh Git status and inspect staged/unstaged changes. Preserve unrelated work, including in-progress Quick Setup changes.
- Inventory every Markdown page, including unpublished pages, compatibility pages, and chapter landing pages.
- Record for each: current file path, current route, title, publication/visibility state, destination, proposed route, action (retain, move, merge, compatibility/history, defer), and redirect handling.
- Record assets, downloads, explicit anchors, and existing redirects with their owning page.
- Resolve old redirect targets directly to final destinations; avoid redirect chains.
- List new landing pages and chapter heading changes.

### 2. Validate the Grav migration approach

- Inspect the live site's Grav configuration, theme navigation, and deployment process.
- Choose and test the redirect mechanism, including anchor preservation.
- Confirm unpublished-parent behavior.
- Ensure `RESTRUCTURING_PLAN*.md`, `AGENTS.md`, `WRITING_GUIDELINES.md`, and other contributor files are excluded from publication and navigation.

### 3. Move content in controlled batches

Suggested batches, each reviewable on its own:

1. Create the new chapter folders and landing pages.
2. Move Core Setup, Payments & Pricing, Emails & Notifications.
3. Move Displaying Events, Features, Managing, Frontend Management.
4. Move Integrations, Automation & Maintenance, Troubleshooting, FAQs; retire the old Plugins, Paid Add-ons, and Advanced Features chapters.
5. Update all internal links and redirects; add the Plugin & Add-on Index.

For every batch:

- Move pages together with their media and downloads.
- Keep content, field references, and owner decisions unchanged; mechanical moves only.
- Update route-based links, image/download URLs, and cross-page anchors.
- Keep old URLs working through the tested mechanism.
- Do not modify extension source, commit, or publish without an explicit request.

### 4. Content pass (separate from the move)

- Merge duplicates listed above.
- Write the new content listed above.
- Remove duplicated workflow text from scheduled task pages.

### 5. Verify the result

- Compare the final manifest with the original inventory: no page or asset disappears without a recorded decision.
- Check local links, downloads, images, anchors, and redirects, including the PayPal URL used by the extension.
- Render representative pages from every changed chapter, including deeply nested pages.
- Check sidebar order, breadcrumbs, previous/next navigation, search, and table-of-contents behavior.
- Test representative old URLs, including the existing Basic Setup / Paid Add-ons redirects.
- Confirm unpublished and historical material has not become public.
- Review the final Git diff and report any validation that could not be completed.

## Acceptance criteria

- An administrator can tell which chapters are required to accept a first registration (1–5) and which are optional (6–10).
- All payment, pricing, tax, discount, and invoice topics are found in one chapter.
- Invoices, deposits, customer cancellation, tickets, certificates, and multilingual setup can be found without knowing a plugin name.
- Related display methods are discoverable together.
- Each workflow has one maintained guide; scheduled task pages are parameter references.
- Every current plugin and paid add-on is listed by exact name in the Plugin & Add-on Index.
- Existing improvements, settings references, media, downloads, and accepted behavior are preserved.
- Existing public URLs, including the one in the extension source, remain usable.
- The hierarchy and migration manifest have been reviewed before implementation begins.

## Progress

| Stage | Status |
| --- | --- |
| Review current hierarchy and identify structural issues | Completed. |
| Original proposal (`RESTRUCTURING_PLAN.md`) | Completed. |
| Revised proposal (this document) | Completed; pending owner review. |
| Owner decisions | Pending. |
| Exhaustive file/route migration manifest | Not started. |
| Live Grav route/navigation verification | Not started. |
| Content moves and navigation changes | Not started. |
| Content pass (merges, new pages) | Not started. |
| Post-migration validation | Not started. |
