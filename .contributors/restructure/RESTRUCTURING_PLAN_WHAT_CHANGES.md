# What changed: original vs revised restructuring plan

Compares `RESTRUCTURING_PLAN.md` (original, unchanged) with `RESTRUCTURING_PLAN_revised.md`. Internal contributor document; not for publication.

Prepared: 5 December 2026

## Summary

The revised plan keeps the original's direction: a Features chapter grouped by goal, plugins placed by purpose, one Displaying Events chapter, configuration separated from operations, old URLs preserved, and pages moved rather than rewritten. Most of the original's migration sequence is kept.

It changes six structural decisions and adds the items the original left open or did not cover.

| # | Change | Why it matters |
| --- | --- | --- |
| 1 | New top-level chapter **Payments & Pricing** | Payment setup was split between Core Setup and Features. |
| 2 | **Emails & Notifications** moved from position 7 to position 4 | Messages must be reviewed before taking registrations. |
| 3 | **Recurring Events** and **Additional Dates** stay in Core Setup / Events | Avoids splitting event creation across chapters. |
| 4 | **Integrations** limited to external services; new Features group **Users & Access** | User-group plugins were split between two chapters. |
| 5 | **MPDF** moved from Maintenance to Features / Tickets, Attendance & Documents | It controls PDF output, not maintenance. |
| 6 | Features groups as **real folders**, decided before the manifest | It fixes every Features URL. |

## Chapter order: side by side

| Original | Revised |
| --- | --- |
| 1 Getting Started | 1 Getting Started |
| 2 Core Setup | 2 Core Setup |
| — | **3 Payments & Pricing** (new) |
| 7 Emails & Messages | **4 Emails & Notifications** (moved up, renamed) |
| 3 Displaying Events | 5 Displaying Events |
| 4 Features | 6 Features |
| 5 Managing Events & Registrants | 7 Managing Events & Registrants |
| 6 Frontend Management | 8 Frontend Management |
| 8 Integrations | 9 Integrations (narrower scope) |
| 9 Scheduled Tasks & Maintenance | 10 **Automation & Maintenance** (renamed) |
| 10 Troubleshooting | 11 Troubleshooting |
| 11 FAQs | 12 FAQs (reduced; may fold into Getting Help) |
| 12 Developer Documentation | 13 Developer Documentation |

12 chapters become 13.

## Structural changes in detail

### 1. Payments & Pricing becomes its own chapter

| | Original | Revised |
| --- | --- | --- |
| Payment methods and 15 provider guides | Core Setup | Payments & Pricing |
| Tax | Features / Pricing & Payments | Payments & Pricing |
| Coupons, Discount Bundles, Deposit Payment, PDF Invoices | Features / Pricing & Payments | Payments & Pricing |
| Coupon Generator | Features / Pricing & Payments | Payments & Pricing / Discounts |
| E-Invoice, Billit (paid add-ons) | Integrations / External Services | Payments & Pricing / Invoices |

**Reason:** For a site that sells registrations, choosing payment methods, tax, discounts, and invoices is one task. The original put payment methods in Core Setup and everything else in Features, so readers had to use two chapters. Tax is not optional for sites that must charge it. This is also the largest topic area (15 provider guides; Coupons alone is about 4,000 words). This answers the original's open question 2 ("should Pricing & Payments become its own top-level chapter?") with yes.

**Effect:** Core Setup gets smaller. Features loses its Pricing & Payments group.

### 2. Emails & Notifications moved up to chapter 4

| | Original | Revised |
| --- | --- | --- |
| Position | 7, after Frontend Management | 4, after Payments & Pricing |
| Title | Emails & Messages | Emails & Notifications |
| Use Email Logs | Troubleshooting | Emails & Notifications (as Email Logs) |

**Reason:** Getting Started and the setup landing page both tell administrators to review messages before accepting registrations. Placing that chapter after Frontend Management contradicts the setup order. Email logs are a feature for checking delivery, not only a troubleshooting step.

### 3. Recurring Events and Additional Dates stay with events

| | Original | Revised |
| --- | --- | --- |
| Recurring Events | Features / Event Dates & Content | Core Setup / Events |
| Additional Dates | Features / Event Dates & Content | Core Setup / Events |
| Features group | Event Dates & Content | **Event Content** (dates removed) |

**Reason:** Recurring settings are a tab of the event form, and both pages answer "how do I create an event on several dates?". The original split the Events subtree three ways (Core Setup, Features, Managing). The revised plan only moves event operations (import, export, cancel, email registrant list) to Managing, as the original did.

### 4. Integrations limited to external services; new Users & Access group

| Page | Original | Revised |
| --- | --- | --- |
| Joomla Groups Integration | Integrations / Accounts & Access | Features / Users & Access |
| Assign Checked-in Registrants To User Groups | Features / Tickets & Attendance | Features / Users & Access |
| Content Restriction | Integrations / Accounts & Access | Features / Users & Access |
| User - Events Booking | Integrations / Accounts & Access | Features / Users & Access |
| Synchronize Profile Data | Integrations / Profiles & Accounts | Features / Users & Access |
| Group Member Account | Features / Registration Options | Features / Users & Access |
| Auto Membership | Integrations / Accounts & Access | Integrations / Accounts & Memberships (unchanged in effect) |

**Reason:** These pages use only Joomla core and Events Booking; they do not connect to an outside service. The original also put the two user-group plugins (on registration, on check-in) in different chapters. Group Member Account creates Joomla user accounts, so it belongs with user and access topics.

**Rule in the revised plan:** Integrations = external services or other extensions (AcyMailing/Mailchimp, Membership Pro, Zoom, Google, analytics, webhooks, JComments).

### 5. MPDF moves to the documents group

| | Original | Revised |
| --- | --- | --- |
| MPDF | Scheduled Tasks & Maintenance / PDF Generation | Features / Tickets, Attendance & Documents |
| Group name | Tickets & Attendance | Tickets, Attendance & Documents |

**Reason:** mPDF changes how invoices, tickets, and certificates are rendered, including fonts. Administrators look for it next to those features, not in maintenance.

### 6. Features groups as folders; decided up front

| | Original | Revised |
| --- | --- | --- |
| Decision | "Use grouped navigation" without saying folders or headings; slugs deferred to the manifest | Recommends real group folders with landing pages, decided before the manifest |

**Reason:** About 40 Features pages in one flat sidebar is hard to scan. Whether groups are folders determines every Features URL, so it cannot wait until the manifest is written.

## Other placement changes

| Page | Original | Revised | Reason |
| --- | --- | --- | --- |
| Checked In Notification | Features / Tickets & Attendance | Same | Unchanged; listed because notification plugins otherwise go to Emails. |
| New Events, Full Event, Failure Payment Notification | Emails & Messages / Notifications | Emails & Notifications / Notification Plugins | Same idea, new chapter. |
| Countries & States | Core Setup / Registration Forms | Same | Unchanged. |
| Translation, Multilingual | Features / Language & Wording | Features / Language | Label shortened only. |
| Plugin Index | Location undecided; Integrations suggested | Last page of Features, titled **Plugin & Add-on Index** | Most plugins are not integrations. |
| Paid Add-ons index | Separate secondary index | Merged into Plugin & Add-on Index; paid add-ons marked on their own pages | One lookup page instead of two. |
| Licensing FAQs (5 pages) | Retained in FAQs; consolidation deferred | Merge into Getting Help | Purchasing questions are support information. |
| Recipe FAQs (date format, event without date, confirm email field, multiple ticket types, disable email) | Retained; consolidation deferred | Merge into the relevant guides | Each answer belongs to an existing guide. |
| FAQ: Inaccessible file error, Helix conflict | FAQs | Troubleshooting | They are problems with fixes. |

## Additions not in the original

| Addition | Detail |
| --- | --- |
| Missing guide identified | Registration types (individual, group, shopping cart). Referenced in about 50 and 44 pages, with no guide of its own. Scheduled as new content after the move. |
| URL used by the extension | The 5.12.0 source links to `/basic-setup/payment-plugins/paypal#use-paypal-with-none-supported-currency`. Its redirect must keep the anchor. |
| Scale of link updates | About 670 internal links use absolute routes; 261 point to `/basic-setup/...`. |
| Redirect mechanism compared | Site-level Grav redirects (fewer files; configuration not in this repo) vs. stub pages (in repo; about 150 stub folders). Test before bulk moves. |
| Broken link found | A link to `/common-tags` has no matching route. |
| Explicit duplicates list | Reminder and SMS task pages vs. feature pages; two update troubleshooting pages; two invoice-logo pages; two dated troubleshooting pages for owner review. |
| Scheduled task pages role | Stated as parameter references only; workflow text removed in a content pass. |
| Separate content pass | Merges and new pages are a phase after the mechanical move, so moves stay reviewable. |
| Suggested move batches | Five batches, ordered by chapter. |
| Proposed folder names | Tentative slugs per chapter, to make URL impact visible during review. |
| Per-page placement tables | Each chapter lists its pages with current folders, rather than only the Basic Setup and plugin tables. |
| Compatibility table | Treatment for each stub, unpublished, removed, and deprecated page. |
| Admin menu coverage | Optional review of Themes, Export Templates, Mass Mail Templates, Share Translation. |
| Getting Started notes | Update the Introduction feature table to map onto chapters; add "next steps by goal" to Quick Setup; preserve the uncommitted Quick Setup changes. |
| Configuration-vs-operations table | Adds Online payment methods ↔ Refund Registration. |
| Acceptance criteria | Adds: required vs. optional chapters are clear; all payment topics in one chapter; every plugin in the index; the extension's PayPal URL still works. |

## Renamed items

| Item | Original plan | Revised plan |
| --- | --- | --- |
| Chapter: Emails & Messages | Emails & Messages | Emails & Notifications |
| Chapter: Scheduled Tasks & Maintenance | Scheduled Tasks & Maintenance | Automation & Maintenance |
| Chapter: Troubleshootings | Troubleshooting | Troubleshooting (same) |
| Setup Reminder | Not renamed (placed as "Email Reminders" group label) | Email Reminders |
| Setup Waiting List | Not renamed | Waiting List |
| Use Email Logs | Not covered | Email Logs |
| Features group: Event Dates & Content | Event Dates & Content | Event Content |
| Features group: Tickets & Attendance | Tickets & Attendance | Tickets, Attendance & Documents |
| Features group: Privacy & Registration Protection | Privacy & Registration Protection | Privacy & Spam Protection |
| Features group: Language & Wording | Language & Wording | Language |

The original's proposed renames (Frontend Items -> Displaying Events, Invoicing Integration -> PDF Invoices, Enable Cancel Registration -> Customer Cancellation, Send Registrants -> Email a Registrant List) are kept.

## Unchanged from the original

- Status: draft, internal, no implementation without approval.
- Getting Started as the guided first-use journey; Configuration and Quick Setup kept there.
- Core Setup keeps categories, locations, event concept/form/custom fields, the registration custom fields subtree, and countries and states.
- Displaying Events combines menu pages, site modules, Easy View, article embedding, attendee lists, and search.
- Latest Registrants (administrator module) goes to Managing.
- Event import, export, cancel, and send-registrants go to Managing.
- Additional Event Managers goes to Frontend Management.
- Features groups Registration Options and Privacy keep the same pages (except Group Member Account, now in Users & Access).
- Waiting list, ticket types, and cancellation distinctions.
- Email tags under the emails chapter.
- Tools and Actions Log under maintenance.
- Third-Party Templates kept unpublished and reviewed page by page; old Paid Add-ons redirects preserved.
- Configuration vs. operations separation with reciprocal links.
- Migration sequence: manifest, Grav validation, controlled batches, verification.

## How the revised plan answers the original's open questions

| Original question | Revised answer |
| --- | --- |
| 1. Is the twelve-chapter order appropriate, with Features at 4? | No. Use 13 chapters in setup order: Payments & Pricing at 3, Emails & Notifications at 4, Displaying Events at 5, Features at 6. |
| 2. Should Pricing & Payments be top-level? | Yes, including payment methods and tax. |
| 3. One or two management chapters? | One chapter, with Registrants and Events groups. |
| 4. Keep custom fields and payment provider guides in Core Setup? | Custom fields: yes. Payment providers: move to Payments & Pricing. |
| 5. Where do Plugin Index and Paid Add-ons go? | One Plugin & Add-on Index as the last page of Features. |
| 6. Combine Scheduled Tasks and Maintenance? | Yes, as Automation & Maintenance. Task pages are parameter references; feature guides own workflows. |
| 7. Are the proposed title changes acceptable? | Yes, plus the renames listed above. |

## New decisions the revised plan asks for

These replace the original's open questions; full list in the revised plan.

1. The 13-chapter order.
2. The six Features groups.
3. Features groups as folders (recommended) or headings only.
4. Recurring Events and Additional Dates in Core Setup (recommended).
5. Integrations limited to external services.
6. Plugin & Add-on Index location.
7. Redirect mechanism: site-level configuration or stub pages.
8. FAQs as a chapter or part of Getting Help.
9. Registration types: new page or expanded Basic Concept.
10. Title changes.
