# Documentation restructuring plan

Status: **Approved and implemented on branch `restructure`; uncommitted and unpublished**

Prepared: 5 December 2026

Updated: 5 December 2026, after comparing `RESTRUCTURING_PLAN_revised.md` and `RESTRUCTURING_PLAN_WHAT_CHANGES.md`. This is the consolidated working proposal; those two files remain unchanged as review inputs. Decisions and exceptions are recorded below.

Final feedback review: 5 December 2026. Corrected the purpose, required first-use email links, and page grouping; added explicit URL-reuse and planning-file policies. Implementation was approved by the owner; see the execution checkpoint below.

Documentation target: Events Booking 5.12.0

This is an internal contributor document. Do not include it in public Grav navigation or published documentation. The owner subsequently approved implementation. The proposal and decision history below are retained for review; see IMPLEMENTATION_REPORT.md for the implemented result and verification limits.

## Purpose

Organize the guide around the questions of an experienced Joomla administrator:

1. How do I install the extension and complete a first registration?
2. What event records and registration forms must I configure?
3. How do I display events on my website?
4. If I charge for registration, how do I configure payment methods, pricing, tax, discounts, and invoices?
5. Which optional features fit my events, and how do I enable them?
6. How do I configure messages, recipients, reminders, and notifications?
7. How do I manage events, registrants, payments, and attendance day to day?
8. How do I delegate management through the frontend?
9. How do I connect other services and extensions?
10. How do I schedule tasks and maintain the installation?

Troubleshooting, FAQs, and Developer Documentation provide support and reference alongside this journey. These questions describe the chapter organization, not a requirement to finish every chapter before launch. Essential message checks belong in the first-registration walkthrough.

Preserve the improvements already made to individual pages. Restructuring should primarily change organization, navigation, links, and chapter introductions, rather than trigger another general rewrite.

## Findings from the structure review

The current guide has 16 top-level chapters. Its organization mixes setup order, administrator tasks, and implementation types such as modules, plugins, and paid add-ons.

- Basic Setup contains both foundational configuration and optional workflows: deposits, invoices, cancellation, waiting lists, reminders, analytics, and integrations.
- Advanced Features contains ordinary product capabilities such as tickets, certificates, badges, and multilingual support. Its position and name make these harder to discover.
- Related display methods are split between Frontend Items, Modules, Plugins, and Advanced Features.
- A reader looking for speakers, ticket types, or waiting-list promotion must currently know to look under Plugins.
- Event setup also contains operational tasks such as importing/exporting events, emailing registrant lists, and cancelling events.
- The Basic Setup landing page still links to EU Tax Rules separately, although the hidden EU Tax Rules page points to the combined Tax guide.
- The old Basic Setup / Paid Add-ons branch is unpublished and contains eight redirects to maintained event guides. These are compatibility routes, not active chapter content.
- The unpublished Third-Party Templates branch contains troubleshooting copies, including four files identical to files in Troubleshooting.
- Deprecated module instructions and legacy system-plugin pages need deliberate handling outside the current-version navigation.
- FAQs mix purchasing questions, feature comparisons, configuration recipes, and troubleshooting.

These are findings about the repository's content and hierarchy. Actual live Grav visibility, URL handling, and redirect behavior have not been validated as part of this review. The review is not a new source-code verification of every guide's technical claims.

## Proposed chapter order

Chapter titles and order below are proposals. Exact folder names, public slugs, and redirects will be defined in a separate migration map after review.

| Order | Chapter | Scope |
| --- | --- | --- |
| 1 | Getting Started | Introduction, requirements, installation and upgrades, essential configuration, Quick Setup, getting help. |
| 2 | Core Setup | Categories, locations, event concepts and event form reference, recurring events and additional dates, registration custom fields, countries and states. |
| 3 | Displaying Events | Menu layouts, calendars, event lists, registration pages, customer registration history, site modules, embedding content in articles, search. |
| 4 | Payments & Pricing | Payment methods and provider guides, tax, coupons, discount bundles, deposits, PDF invoices, and electronic invoicing integrations. |
| 5 | Features | Optional registration rules, tickets and attendance, document generation, event content, users and access, privacy, and localization. |
| 6 | Emails & Messages | Message editing, recipients and overrides, email/SMS reminders, conditional text, notifications, email logs, and email tag references. |
| 7 | Managing Events & Registrants | Administrative event and registration operations, payments, refunds, communication, attendance, imports, exports, and document downloads. |
| 8 | Frontend Management | Event/location submissions, permissions, organizer management, exports, and additional event managers. |
| 9 | Integrations | External services and other extensions: newsletters, memberships, Zoom, calendars/spreadsheets, analytics, and webhooks. Link to electronic invoicing and profile integration guides in their task-oriented homes. |
| 10 | Scheduled Tasks & Maintenance | Scheduler setup, task references, cleanup, administrator tools, and action logging. |
| 11 | Troubleshooting | Symptom-based help for payments, email, updates, maps, PDFs, imports, and display problems. |
| 12 | FAQs | Short answers and comparisons, with links to maintained feature and configuration guides. |
| 13 | Developer Documentation | Layout customization, custom validation code, extension events, payment plugin development, and code overrides. |

Getting Started remains the guided first-use journey. The later chapters are references that administrators can enter according to their needs; they are not all prerequisites for accepting registrations.

Displaying Events stays in position three because publishing a usable calendar or event list is relevant to free, paid, and display-only sites. Payment setup follows as a substantial reference chapter for sites that charge. Features remains easy to find in position five. Essential email review must be linked directly from Configuration, Quick Setup, and the Core Setup landing page before migration is complete; chapter order must not imply that administrators should postpone it until launch. Configuration and the current Basic Setup landing page already contain this link. Quick Setup currently mentions checking messages but lacks the direct setup link; adding it is a required migration task, not completed work.

## Core Setup boundaries

Keep Core Setup focused on the foundations of a working installation:

- Categories and locations.
- Event concepts, adding/configuring an event, recurring events, additional dates, event custom fields, and configuring the administrator event form.
- Registration custom fields and their existing field-type, assignment, fee, quantity, validation, and input-mask references.
- Countries and states used by registration forms.

Keep the registration custom field subtree together initially. Payments & Pricing should link to Custom Fee Fields rather than duplicate its setup instructions. The developer-only portion of server validation can be linked to or extracted into Developer Documentation in a separately reviewed content change.

Core Setup should point to Payments & Pricing for paid registrations, Emails & Messages for essential message review, Tax for taxable registrations, and other optional guides when relevant. Their importance does not require copying their full instructions into Core Setup.

Recurring Events and Additional Dates both answer how to create separately bookable dates. Keep their maintained guides together under Events, with a concise comparison on the Events landing page. Do not create an extra copy under Features merely because one method is implemented by a plugin.

## Payments & Pricing boundaries

Give payment methods, tax, discounts, deposits, and invoices one primary chapter. These are closely connected configuration decisions, and the provider-specific guides make this a substantial reference area in its own right.

- Payment Methods: the existing landing page and provider guides, retaining the distinction between payment plugins and Joomla plugins.
- Tax: the combined Simple Tax, Tax Rules, tax-inclusive pricing, and EU VAT guide.
- Discounts: coupons, discount bundles, and Coupon Generator.
- Deposit Payment: link to payment requests, remaining-payment messages, and scheduled reminders.
- Invoices: PDF Invoices, E-Invoice, and Billit. Identify separately purchased add-ons on their guides and in the shared index.

Link to Custom Fee Fields, event pricing/group rates, and Ticket Types where relevant. Their detailed configuration stays with the maintained field, event, or feature guide. Refunds, payment requests, and invoice exports stay under Managing Events & Registrants; payment automation stays in the scheduled-task reference.

The landing page should distinguish baseline paid-event setup from optional discounts, deposits, and invoicing. Free and display-only sites do not need to work through this chapter. Electronic invoicing is an intentional exception to the general Integrations grouping: readers choosing invoice options should find it beside PDF invoices, with a link from Integrations.

The event form reference should continue to describe relevant fields and link to dedicated feature guides. Moving a feature guide must not remove useful field coverage from that reference.

## Features chapter

Use grouped navigation rather than a long flat list. Group labels are proposed documentation labels, not Joomla UI labels.

| Group | Topics |
| --- | --- |
| Registration Options | Ticket types, waiting lists, customer cancellation, overlap prevention, event dependencies, automatic registration, automatic group member records. |
| Tickets, Attendance & Documents | PDF tickets, QR-code check-in, certificates, name badges, check-in notifications, and mPDF configuration. |
| Event Content | Speakers, agendas, sponsors, attachments, galleries, related events, inline maps. |
| Users & Access | Joomla user-group assignment on registration or check-in, group member accounts, content restriction, profile synchronization, and User - Events Booking. |
| Privacy & Registration Protection | CAPTCHA, email restrictions, privacy acceptance and documented data-handling options. |
| Language & Wording | Interface wording changes and multilingual event, form, message, and document content. |

Each existing guide should have one primary home. Related sections should link to it rather than maintain copies.

Use real group folders with short landing pages for these six Features groups, subject to testing sidebar depth and navigation in the installed Grav theme. Set the grouping before preparing the route manifest; finalize exact slugs in the manifest after that check. Avoid additional nesting unless it materially helps navigation.

Users & Access groups account creation, profile data, and access rules by administrator purpose. The existing Synchronize Profile Data guide also covers third-party extensions; it is not a Joomla-only feature. Keep that mixed workflow together and link to it from Integrations. Membership Pro subscription creation (Auto Membership) remains in Integrations, with a pointer from Users & Access.

Preserve these distinctions:

- Ticket Types configures what people book; PDF Tickets generates admission documents.
- Waiting-list signup, displaying a waiting list, notifying applicants, and automatically promoting applicants are related but separate capabilities.
- Customer cancellation, administrator cancellation of a registration, and cancelling an entire event are different workflows.
- Name badges are not simply another PDF ticket format; preserve their existing printing guidance.
- Editing interface wording and configuring a multilingual site are related tasks that can remain separate guides in the same group.
- Keep the two user-group assignment guides together, while linking the check-in-based guide from Tickets, Attendance & Documents.

## Placement of existing chapters

This table covers all current top-level chapters. It is a chapter/subtree proposal, not yet the exhaustive file-and-route migration manifest.

| Current chapter | Proposed treatment |
| --- | --- |
| `01.getting-started` | Retain as Getting Started. Preserve the recent Configuration and Quick Setup improvements. |
| `02.basic-setup` | Split between Core Setup, Payments & Pricing, Features, Emails & Messages, Integrations, and operational guides as detailed below. Preserve compatibility routes. |
| `03.frontend-items` | Move under Displaying Events / Menu Pages. Retain distinct menu-type references. |
| `04.modules` | Move site modules under Displaying Events / Modules. Place Latest Registrants, an administrator module, under Managing Events & Registrants. |
| `05.plugins` | Place each current guide by its purpose. Use the shared Plugin & Add-on Index to link to those guides by exact plugin name. |
| `06.paid-add-ons` | Place Google Calendar/Sheets under Integrations and E-Invoice/Billit under Payments & Pricing / Invoices. Include all in the shared index and preserve old routes. |
| `07.registrants-management` | Retain its operational guides within Managing Events & Registrants. |
| `08.frontend-management` | Retain as Frontend Management; add the Additional Event Managers guide to this grouping. |
| `09.advanced-features` | Distribute tickets, check-in, certificates, badges, and multilingual guidance into Features; Easy View goes under Displaying Events / Modules. Handle deprecated EB View separately. |
| `10.scheduled-tasks` | Retain task references under Scheduled Tasks & Maintenance; group active tasks by purpose. Keep historical/unpublished material outside current navigation. |
| `11.email-tags` | Place under Emails & Messages / Email Tag Reference. Preserve message-specific tag scopes. |
| `12.tools` | Place under Scheduled Tasks & Maintenance / Administrator Tools. |
| `13.developer-documentation` | Retain as Developer Documentation near the end of the guide. |
| `14.troubleshootings` | Retain as Troubleshooting; group navigation by symptom or subsystem where useful. Move Use Email Logs to Emails & Messages and retain a troubleshooting pointer. |
| `15.third-party-templates` | Keep its unpublished status during migration. Review duplicate child pages individually; preserve useful content and old links without adding a current top-level chapter. |
| `16.faqs` | Retain FAQs. Link recipes and troubleshooting answers to their primary guides; consolidate only after comparing content. |

## Placement of Basic Setup topics

| Current topic/subtree | Proposed primary home | Notes |
| --- | --- | --- |
| Categories | Core Setup | Retain the existing configuration reference. |
| Locations | Core Setup | Link to frontend venue management and map display guides. |
| Events / Basic Concept | Core Setup / Events | Keep workflow selection near event setup. |
| Events / Add New Event | Core Setup / Events | Keep the form reference and useful feature pointers. |
| Events / Recurring Events | Core Setup / Events | Keep beside Additional Dates, with a comparison of when to use each method. |
| Events / Event Custom Fields | Core Setup / Events | Keep distinct from registration custom fields. |
| Events / Customize Event Form | Core Setup / Events | Link to frontend submission settings separately. |
| Events / Import Events and Export Events | Managing Events & Registrants / Events | Preserve templates and other downloads. |
| Events / Send Registrants | Managing Events & Registrants / Events | Proposed title: Email a Registrant List. Link to the scheduled equivalent; communication is a task label, not another management group. |
| Events / Cancel Event | Managing Events & Registrants / Events | Keep separate from registration cancellation. |
| Custom Fields and all child guides | Core Setup / Registration Custom Fields | Retain this subtree initially; cross-link fee and quantity guides from related features. |
| Payment Plugins and provider guides | Payments & Pricing / Payment Methods | Keep payment plugins distinct from Joomla plugins; include them in the shared index with their type clearly marked. |
| Tax Rules (current title: Tax) | Payments & Pricing / Tax | Include Simple Tax, Tax Rules, and EU VAT in the maintained guide. |
| EU Tax Rules | Compatibility page pointing to Tax | Remove the separate item from normal navigation; retain the old URL. |
| Coupons | Payments & Pricing / Discounts | Preserve import/export and assignment guidance. |
| Discount Bundles | Payments & Pricing / Discounts | Keep cart and single-event distinctions. |
| Emails & Messages | Emails & Messages | Primary shared message configuration guide. |
| Invoicing Integration | Payments & Pricing / Invoices / PDF Invoices | Proposed title clarifies that this guide configures built-in invoices. |
| Enable Cancel Registration | Features / Registration Options / Customer Cancellation | Keep administrator cancellation under management. |
| Deposit Payment | Payments & Pricing | Link to remaining-payment requests, messages, and scheduled reminders. |
| Waiting List | Features / Registration Options | Link to display, notification, and automatic promotion guides. |
| Auto Reminder | Emails & Messages / Email Reminders | Explain the workflow here; keep scheduler parameters in the task guide. |
| Newsletters Integration | Integrations / Newsletters | Keep separate from registration confirmations and event reminders. |
| Synchronize Profile Data | Features / Users & Access | Link from registration fields and Integrations; retain Joomla and third-party profile systems in this one guide. |
| Enable Captcha | Features / Privacy & Registration Protection | Link from registration setup and frontend submission. |
| Conversion Tracking Code | Integrations / Analytics & Tracking | Link to Google Analytics Purchase and Meta Pixel Purchase. |
| GDPR | Features / Privacy & Registration Protection | Keep documented controls and scope; do not imply legal certification. |
| Countries & States | Core Setup / Registration Forms | These are registrant address lists, not event venues. |
| SMS Reminders | Emails & Messages / SMS | Link to gateway requirements and scheduled task reference. |
| Conditional Text | Emails & Messages / Conditional Text | Link from invoices because it can also apply to document output. |
| Translation | Features / Language & Wording | Keep separate from multilingual content configuration. |
| Old Paid Add-ons branch | Compatibility handling only | Preserve existing redirects and unpublished state pending route verification. |

## Placement of plugin and integration guides

Move by purpose rather than by implementation. Keep exact plugin names visible in the guides and the Plugin & Add-on Index so administrators can still find the corresponding plugin.

| Destination | Existing guides |
| --- | --- |
| Features / Registration Options | Ticket Types, Prevent Overlap Registration, Event Dependencies, Auto Group Members, Auto Registration, Move Registrants. Move Registrants and Waiting List are sibling pages with reciprocal links, not nested folders. |
| Payments & Pricing / Discounts | Coupon Generator; cross-link from Coupons. |
| Features / Tickets, Attendance & Documents | Checked In Notification, MPDF. Link mPDF from invoices, tickets, certificates, and PDF troubleshooting. |
| Features / Event Content | Attachments, Map, Speakers, Agendas, Sponsors, Gallery, Related Events. |
| Core Setup / Events | Additional Dates, beside Recurring Events. |
| Features / Privacy & Registration Protection | Emails Restriction. |
| Displaying Events / Attendee Lists | Registrant List and Waiting List display plugins, alongside the corresponding frontend list references. Explain the different display methods without duplicating their setup. |
| Displaying Events / Article Embedding | Content - Category, Content - Event, Content - Registration Form, Content Speakers. |
| Displaying Events / Search & Discovery | Smart Search, Google Structured Data. |
| Frontend Management | Additional Event Managers. |
| Emails & Messages / Notifications | New Events Notification, Full Event Notification, Failure Payment Notification. |
| Features / Users & Access | Joomla Groups Integration, Assign Checked-in Registrants To User Groups, Group Member Account, User - Events Booking, Content Restriction. |
| Integrations / Accounts & Memberships | Auto Membership. Cross-link from Users & Access. |
| Integrations / External Services | Zoom Integration, JComments, Google Calendar, Google Spreadsheet. |
| Payments & Pricing / Invoices | E-Invoice, Billit; also link from Integrations. |
| Integrations / Analytics & Tracking | Google Analytics Purchase, Meta Pixel Purchase. |
| Integrations / Webhooks | Webhook. Link developer-oriented payload details from Developer Documentation. |
| Core Setup / Registration Custom Fields | Fields Assignment. |
| Scheduled Tasks & Maintenance / Audit | Actions Log. |
| Compatibility or historical material | Checked-in User Groups duplicate, old Search plugin, Offline Payment Handle system plugin, Incomplete Payment Notification system plugin, System - Email Registrants, System - Clean Emails Log. Do not promote them into current navigation. |

Use one **Plugin & Add-on Index**, as the last page of Features, linked from Getting Started, Integrations, and the old plugin/add-on entry routes. It is a secondary entry point covering the whole extension, not another top-level chapter or another set of setup guides. List the exact plugin/add-on name, implementation type (including the distinction between payment and Joomla plugins), purpose, maintained guide, and whether a separate purchase is required. Verify names and purchase requirements before filling the index; do not infer them from an old chapter location.

## Remaining chapter organization

- Emails & Messages: shared message configuration, reminders, conditional text, notification guides, Email Logs (currently Use Email Logs), and the existing email tag subtree. Retain this chapter name because it covers form/completion messages as well as notifications and matches the administrator screen. Link Email Logs from troubleshooting and log cleanup from maintenance.
- Managing Events & Registrants: use Events and Registrants groups; group links to payment, communication, attendance, and export operations on the landing page without automatically adding several more folder levels. Keep Latest Registrants here as an administrator module.
- Frontend Management: retain the existing subtree and add Additional Event Managers. Customer Registration History remains under Displaying Events; it is not organizer management.
- Integrations: primarily external services and other Joomla extensions, grouped by purpose. Link to the invoicing and profile guides in their primary homes instead of splitting or copying them.
- Scheduled Tasks & Maintenance: retain a clear Scheduled Tasks entry, group task links by reminders/payments, reports, and cleanup, then include Tools and Actions Log. Keep the explicit chapter title rather than Automation & Maintenance: plugin-driven automation also appears elsewhere.
- Troubleshooting: group links by email, payments, updates/database, PDFs, maps, import/export, display/templates, and routing. Review FAQ troubleshooting recipes for relocation in the later content pass.
- FAQs: retain as a chapter for now. Reassess scope after comparing the actual answers; do not reduce it to two payment comparisons or expand Getting Help into a licensing manual by default.

## Separate configuration from operations

| Feature configuration | Administrative operation |
| --- | --- |
| Customer cancellation | Cancel registrations as an administrator. |
| Certificates | Send or download certificates. |
| PDF invoices | Export invoices. |
| PDF tickets and scanning setup | Export tickets and perform manual check-in/check-out. |
| Deposit payments | Request outstanding payment. |
| Online payment methods | Refund a registration. |
| Email templates and recipients | Send mass mail or resend confirmation emails. |

Use short reciprocal links. Preserve a single maintained explanation of each procedure.

## Decisions from the revised-plan review

These are editorial recommendations selected for this consolidated plan. The owner can review the result; this planning update does not authorize migration.

| Revised proposal | Decision | Reason |
| --- | --- | --- |
| Separate Payments & Pricing chapter | Adopt. | Payment methods, tax, discounts, deposits, and invoices form one substantial configuration area. |
| Put payments and emails before website display; Features at six | Modify. | Keep Displaying Events at three, Payments & Pricing at four, Features at five, and Emails & Messages at six. Not every site takes payments, and the requested Features chapter should remain prominent. Essential message checks stay explicit in the first-use journey. |
| Recurring Events and Additional Dates under Core Setup / Events | Adopt. | Keep related event-creation methods together. |
| Users & Access group; external focus for Integrations | Adopt with exceptions. | Group Joomla account/access tasks together, but keep mixed profile workflows intact. Electronic invoicing belongs beside invoice choices. |
| mPDF beside document features | Adopt. | PDF output and fonts are document configuration, not maintenance. |
| Real Features group folders | Adopt as the intended hierarchy. | Improve sidebar scanning; test theme depth before fixing slugs in the manifest. |
| One Plugin & Add-on Index at the end of Features | Adopt. | Preserve exact-name lookup without duplicate guide collections. Include payment plugins with their type clearly identified. |
| Move Email Logs beside message configuration | Adopt. | Logging is useful during setup and routine verification as well as troubleshooting. |
| Rename Emails & Messages, Scheduled Tasks & Maintenance, and several group labels | Selectively retain existing names. | Emails & Messages covers non-email text; Scheduled Tasks remains an explicit search/navigation term. Keep Language & Wording and Privacy & Registration Protection for their broader scope. |
| Task pages become parameter references only | Modify. | Feature guides own the full workflow; task guides retain concise purpose, prerequisites, scheduling, eligibility/timing, and task-specific consequences needed to configure them safely. Remove duplicated long procedures, not useful local context. |
| Merge licensing FAQs into Getting Help and recipes into other guides | Defer individual merges. | Short answers can be useful entry points. Compare content and reader intent before deciding between a cross-link, move, or merge. |
| Redirect removed system plugins and old Search directly to current replacements | Defer individual redirect decisions. | Replacements can require different prerequisites and migration instructions. Preserve useful historical context and existing unpublished states; do not silently present a replacement as the same feature. |
| Separate moves from substantive content changes | Adopt. | Keep migration reviewable and avoid hiding behavioral corrections or content loss in folder changes. |
| Create a new registration-types guide | Adopt a focused coverage review first. | Basic Concept already explains individual/group and cart workflows. Expand or extract it only where meaningful gaps remain. |
| Numerical page/link counts and redirect-folder estimates | Do not adopt as fixed planning facts. | Regenerate counts from the complete migration manifest rather than rely on approximate totals or estimates of the redirect strategy. |

Proposed public title changes remain: Frontend Items -> Displaying Events; Invoicing Integration -> PDF Invoices; Enable Cancel Registration -> Customer Cancellation; Send Registrants -> Email a Registrant List. Also use Waiting List instead of Setup Waiting List, Email Reminders instead of Setup Reminder, and Email Logs instead of Use Email Logs. These are documentation titles; preserve exact Joomla UI labels within instructions.

## Compatibility evidence and decisions still to validate

### Reuse existing URLs where organization permits

Renaming a chapter or changing its menu position does not by itself justify changing its public slug. Prefer keeping existing folder suffixes, page slugs, and canonical URLs for surviving branches. A descriptive chapter title can differ from its older URL. Ordering prefixes can change where necessary, subject to checking actual routing on the installed site.

- Keep `basic-setup` for Core Setup and preserve the existing Categories, Locations, Events, and Custom Fields paths wherever those pages retain their parentage.
- Prefer retaining `frontend-items`, `registrants-management`, `scheduled-tasks`, and `troubleshootings` as the base slugs of their surviving chapters, despite their revised display titles.
- Keep the `email-tags` subtree's existing public routes if supported by the tested navigation/routing arrangement. Its proposed placement under Emails & Messages is a reader-facing grouping; preserving the physical folder name alone does not preserve a URL if its parent changes. Record the explicit route strategy or compatibility redirect if relocation is necessary.
- Apply the same principle to existing module, tool, and other subtrees proposed for grouping inside a larger chapter. Test whether the theme/routing arrangement supports the intended navigation and unchanged canonical paths; do not assume it does.
- Management's Events and Registrants groups may be landing-page/navigation headings rather than extra URL levels. Preserve the existing registrant child routes when practical. Real folders remain the intended grouping for the new Features chapter.
- When the new organization requires a different route, record the reason and old-to-new mapping, then provide tested compatibility handling. Do not retain duplicate copies of a guide solely to preserve its old path.

The manifest must distinguish display title, navigation parent, physical path, and canonical public route. Classify each route as unchanged, preserved explicitly despite a move, or changed with compatibility handling. Minimize URL changes after satisfying the reader-facing structure; do not rename every branch for cosmetic consistency.

### Verified links and compatibility mechanism

The review confirmed two concrete links in the current files:

- `D:\www\eventbooking\com_eventbooking\admin\languages\en-GB\en-GB.com_eventbooking.ini`, line 890, links to `https://eventbookingdoc.joomservices.com/basic-setup/payment-plugins/paypal#use-paypal-with-none-supported-currency`. The PayPal guide already contains an explicit anchor with that spelling. Preserve both the old route and this anchor at the final destination; test the complete browser URL through the chosen compatibility mechanism. URL fragments are a separate compatibility concern from page paths.
- `11.email-tags/09.deposit-payment-email/docs.md` links to `/common-tags#category-information`; the intended maintained guide is `/email-tags/common-tags#category-information`. Correct it to the final common-tags destination during migration and verify the anchor there.

Choose the Grav compatibility mechanism after inspecting the actual site: configuration redirects/aliases, in-repository compatibility pages, or a tested combination. This plan does not assume a configuration syntax, access to site configuration, or that redirect stubs must be unpublished. Navigation visibility, publication, and routability need separate verification; compatibility endpoints must remain reachable when needed. Retain assets referenced through old page URLs as well as the page redirects themselves.

Do not redirect all removed plugins or unpublished pages automatically. Record a page-specific outcome, retain relevant historical/migration guidance, and keep deprecated EB View reachable from the maintained Easy View guide without putting it in current navigation. Compare the House Keeping task guide before classifying it as obsolete.

## Follow-up content pass

Perform this after the mechanical migration, with focused source verification where behavior changes:

1. Review registration workflow coverage in Basic Concept and Configuration. Prefer improving the maintained explanation; create a separate Registration Workflows guide only if a comparison of individual/group, billing/attendees, and cart behavior warrants it. Do not portray shopping cart as a per-event Registration Type setting.
2. Compare reminder feature guides with their task guides. Keep full workflow ownership in the feature guide, task-specific execution/parameters locally, and useful reciprocal links.
3. Compare the two update troubleshooting guides. Compare missing invoice-logo and black-border guides as related symptoms, not assumed duplicates. Merge only where the resulting page still helps readers find the specific symptom.
4. Evaluate each FAQ recipe for a short pointer, relocation, or merge. Keep purchasing/licensing answers accurate without re-certifying commercial policies from old text. Move true troubleshooting content to Troubleshooting when appropriate.
5. Verify applicability of dated Twitter-icon, blank-template, and Helix troubleshooting before marking them historical. Preserve explicit owner decisions and useful context.
6. Review possible admin-reference gaps for Themes, Export Templates, Mass Mail Templates, and Share Translation. Record confirmed gaps rather than committing to a new page for every menu item.

New chapter/group landing pages and the Plugin & Add-on Index are navigation work needed during migration. They should not be postponed to the later content pass. Keep them concise: scope, choices, and links. Update Introduction and Quick Setup pointers to the new destinations without expanding the first-registration walkthrough into a tour of every feature.

Required first-use navigation task: add a direct link to the maintained Emails & Messages setup guide in Quick Setup's pre-launch message-review instruction. Preserve the existing uncommitted edits to that page. Verify the Configuration and Core Setup links against the final route as well. This task belongs to the navigation migration, not the optional follow-up content pass.

## Planning-file location and publication

Keep the three planning files in their current locations during review. Do not move them into `.planning` by default: that directory is ignored by this repository, so new planning files placed there would normally be omitted from Git, and `.gitignore` does not control Grav publication or deployment of files already present on disk.

The consolidated plan and migration manifest remain versionable contributor materials in `.contributors/restructure`. The location decision was completed during implementation after verifying Grav ignores hidden directories. If the deployment copies the repository's root as public page content, prefer a tracked contributor location outside the served Grav page tree, or an explicit deployment exclusion. Determine that location from the actual site/deployment arrangement rather than guessing a folder name. Relocation is separate from this review and must preserve the owner's ability to find the plan.

Retain the publication check for all contributor files, including AGENTS.md and WRITING_GUIDELINES.md. Moving planning files alone would not remove that requirement. No planning files are relocated by this update.

## Migration sequence after approval

### 1. Create an exhaustive migration manifest

- Refresh Git status and inspect staged/unstaged changes. Preserve unrelated work.
- Inventory every actual Markdown page, including unpublished pages, compatibility pages, and chapter landing pages.
- Record current file path, current public route, title, publication/visibility state, destination, proposed route, action, and compatibility handling.
- Separate proposed navigation grouping from physical paths and canonical routes. Apply the URL-reuse policy above and explain each necessary URL change.
- Give every existing page exactly one outcome: retain, move, merge with a named guide, keep as compatibility/history, or explicitly defer.
- Record assets, download links, explicit anchors, and existing redirects with their owning page.
- Resolve old redirect targets directly to final destinations where possible; avoid introducing redirect chains.
- Specify any new landing pages and changes to manually numbered chapter headings.
- Include links originating in extension source, explicit compatibility anchors, and asset/download URLs in the manifest. Regenerate page/link counts from this inventory.

### 2. Validate the Grav migration approach

- Inspect the actual site's Grav configuration, theme navigation, and deployment process.
- Choose and test the route-preservation mechanism before moving batches of pages.
- Confirm whether unpublished parents affect their children on this installation; do not infer live behavior from folder names alone.
- Ensure this plan, AGENTS.md, WRITING_GUIDELINES.md, and other contributor files are excluded from publication and navigation.
- Include `RESTRUCTURING_PLAN_revised.md` and `RESTRUCTURING_PLAN_WHAT_CHANGES.md` in that exclusion check. Test a nested Features group and the complete PayPal URL before bulk moves.
- Confirm the versionable contributor-file location or deployment exclusions; a Git ignore rule is not a publication control.

### 3. Move content in controlled batches

Suggested batches: Core Setup and Displaying Events; Payments & Pricing and Emails & Messages; Features and its index; management and Integrations; maintenance and support/reference chapters. Create the required landing pages with each batch. Retire old chapter navigation only when its replacement entries are ready.

Update links and compatibility handling in every batch. Do not defer all link updates and redirects until the end; each completed batch must have usable navigation and old entry URLs. Run a final full-guide sweep after all batches.

- Move pages together with their media and downloads.
- Retain useful content, complete field references, and explicit owner decisions.
- Update relative links, route-based links, image/download URLs, and cross-page anchor references.
- Update chapter introductions and navigation to explain scope and point to the maintained guides.
- Add the required direct Emails & Messages setup link in Quick Setup; retain/update the equivalent links in Configuration and the Core Setup landing page. Preserve existing edits to those pages.
- Keep any substantive technical corrections separate from mechanical moves when feasible.
- Preserve old URLs through the tested compatibility mechanism.
- Do not modify extension source code, commit, or publish without an explicit request.

### 4. Review content separately

Work through the follow-up content candidates above. Compare and verify each before changing it; a candidate is not an instruction to merge or delete automatically. Preserve old routes and anchors for any content consolidation.

### 5. Verify the result

- Compare the final manifest with the original inventory: no page or asset should disappear without an explicit recorded decision.
- Check local links, downloads, images, anchors, and redirects.
- Render representative pages from every changed chapter, including deeply nested pages and provider/custom-field guides.
- Check sidebar order, breadcrumbs, previous/next navigation, search results, and table-of-contents behavior.
- Check the direct message-setup links from Configuration, Quick Setup, and Core Setup; confirm the first-registration path includes email review before launch.
- Test representative old URLs, including the existing Basic Setup / Paid Add-ons redirects.
- Test the source-linked PayPal URL including its legacy anchor, and representative old image/download URLs. Confirm the corrected common-tags link reaches its section.
- Confirm unpublished and historical material has not accidentally become public.
- Review the final Git diff and report any validation that could not be completed.

## Acceptance criteria

- An administrator can locate invoices, deposits, customer cancellation, tickets, certificates, and multilingual setup without guessing a plugin name or an advanced chapter.
- Core Setup explains the foundations without becoming a catalogue of every optional feature.
- Payments, tax, discounts, deposits, and invoice choices are discoverable in one chapter; free and display-only sites are not told this chapter is required.
- Related display methods are discoverable together.
- Each workflow has one maintained guide, with purposeful cross-links and searchable plugin names.
- The shared index covers current documented plugins/add-ons by verified name and type. Task guides retain enough local context to configure execution without copying entire feature workflows.
- Existing improvements, settings references, media, downloads, and accepted behavior are preserved.
- Existing public URLs remain usable through validated compatibility handling.
- Surviving routes remain unchanged where practical; any necessary URL change has a recorded reason and compatibility handling. Chapter title changes alone do not trigger route changes.
- Configuration, Quick Setup, and Core Setup all link directly to the maintained message-setup guide.
- The new hierarchy and migration map have been reviewed before implementation begins.

## Progress

| Stage | Status |
| --- | --- |
| Review current chapter hierarchy and identify structural issues | Completed for this proposal. |
| Save proposed structure and placement rules | Completed in this draft. |
| Compare revised proposal and consolidate selected improvements | Completed; decisions recorded in this plan. |
| Final feedback consistency review and URL/storage policies | Completed in this draft; migration tasks remain pending. |
| Owner review and revisions | Approved by the owner on 5 December 2026. |
| Exhaustive file/route migration manifest | Completed: manifest.csv and manifest.json. |
| Live Grav route/navigation verification | Installed Grav tested in an isolated copy; live site not deployed. |
| Content moves and navigation changes | Completed on branch restructure. |
| Separate content pass | Reviewed; focused changes and deferred technical candidates recorded in IMPLEMENTATION_REPORT.md. |
| Post-migration validation | Automated route, asset, link, and theme rendering checks completed; browser review remains a deployment check. |

## Implementation checkpoint

The owner approved implementation on 5 December 2026. Work is on branch `restructure`. The exhaustive manifest is saved beside this plan. Pages and assets have been regrouped; route, asset, link, and theme-rendering checks are complete. See IMPLEMENTATION_REPORT.md and verification.json for evidence and environment-specific review limits. Planning materials now live in the tracked, hidden `.contributors/restructure` directory, which the installed Grav configuration excludes through `pages.ignore_hidden`. No commit or publication has been performed.
