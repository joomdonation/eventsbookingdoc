# Events Booking documentation writing guidelines

## Audience and purpose

Write for experienced Joomla administrators and site builders who are learning Events Booking. They understand Joomla administration, but may not know how this extension organizes events, collects registrations, calculates fees, handles payments, or applies settings.

Help readers choose and configure the feature, understand the consequences, and recognize the expected result. Prefer concise guidance that answers a real setup question. Preserve useful existing content; a review does not require a rewrite.

## Assume Joomla knowledge

Do not teach routine Joomla operations: opening or editing a record, selecting checkboxes, using search and filters, saving, publishing, ordering, or using standard toolbar buttons. Do not add generic New/Edit/Delete sections or explain every toolbar button.

Give the Events Booking navigation path once where it helps readers find the feature. Use `->` and exact UI labels, for example **Events Booking -> Setup -> Categories**. Do not repeat the full path in every step or restore removed dashboard quick-icon instructions.

Mention a standard control when it is necessary to complete an extension-specific workflow. Explain unusual effects, dependencies, or limitations even when the action uses a familiar Joomla button. For example, a publication change may affect selection for new events differently from existing assignments; explain verified effects rather than how to click the status icon.

Treat familiar fields such as **Alias**, **Published**, **Access Level**, **Language**, and metadata as known concepts. Include them only when their Events Booking use differs, affects a setup decision, or needs an exact value for the task. Do not repeat their standard definitions in every feature guide.

## Lead with configuration decisions

Start with a brief explanation of what the feature does and when to use it. Follow with the choices needed for a working configuration. Explain prerequisites beside the setup they enable: required plugins, global switches, permissions, accounts, or related records.

For each consequential setting, answer the relevant questions:

- What should the administrator choose or enter, and when?
- What changes for visitors, registrants, managers, or existing records?
- Does the setting apply globally, to a category, to an event, or to a particular registration context?
- What happens when the value is empty, inherited, overridden, or disabled?
- What other setting or plugin must be configured for it to take effect?

Explain verified precedence explicitly when it matters. Do not assume every setting follows the same global/category/event inheritance rule. Separate display settings from registration eligibility and distinguish configuring a message from enabling or scheduling its delivery.

Avoid descriptions that restate the label, such as "Enable this option to enable the feature." Explain the decision or effect instead. Put important consequences next to the affected choice, rather than in a distant warning section.

## Scale detail to complexity

There is no mandatory page template, heading list, table, example, troubleshooting section, or test procedure. Include only material that helps with this feature.

| Feature or page | Appropriate detail |
| --- | --- |
| Simple record setup, such as a category | Short purpose, navigation, consequential settings and relationships. Ordinary record management needs no tutorial. |
| Feature with interacting settings | Prerequisites, a concise setup sequence, scope/override rules, and an example or result check if useful. |
| Payments, registration fees, recurring events, or automation | Separate meaningful workflows; explain triggers, statuses, timing, dependencies, and failure conditions relevant to configuration. |
| Parameter or tag reference | Compact tables grouped by task or actual UI tab; exact syntax, context, and limitations. Link from the setup guide. |
| Troubleshooting | Symptom, likely causes, focused checks, and corrective action or a link to the maintained setup guide. |

A short page can be complete. A complex feature can need several pages. Do not shorten away necessary behavior or expand a simple feature to match the longest guide.

## Procedures, references, and examples

Use numbered steps for sequences whose order matters. Combine routine actions into the configuration instruction instead of creating a step for each click. Avoid repeating the same information in a quick setup, a detailed procedure, and a table.

Use tables to compare options or provide a useful reference. A setup guide does not need a row for every visible field. Explain common choices first and link to a separate detailed reference when one exists. Keep genuinely useful comprehensive reference material.

Use a small practical example when it clarifies a decision, calculation, assignment, or override. Omit examples that only demonstrate entering a name and saving. Include an expected result or a focused verification step where configuration alone cannot establish success, such as payment status, email delivery, map position, or fee calculation. Do not append a generic "Check the Result" checklist to every page.

### Editorial examples

These illustrate writing choices, not verified product behavior or exact UI instructions.

| Avoid | Prefer |
| --- | --- |
| "Click New. Enter a name. Click Save & Close." | State where to configure the feature, then explain the Events Booking choices that affect its use. |
| "Published: Choose whether the record is published." | Omit the generic definition; describe any verified effect on event selection or existing assignments. |
| "Notification Emails: Enter notification email addresses." | Explain which notifications use these recipients and the verified fallback when the field is empty. |
| A repeated search, edit, publish, and delete tutorial | Explain any extension-specific assignment, publication, or deletion consequences. |

## Accuracy and terminology

Verify changed technical claims against the target source before writing. The confirmed target is Events Booking **5.12.0** at `D:\www\eventbooking`; treat that source as read-only. Check form/layout definitions and English language strings for exact labels, and trace behavior through the relevant models, helpers, and plugins. A tooltip or parameter name alone does not establish its consequences.

- Distinguish Joomla plugins from Events Booking payment plugins, event custom fields from registration custom fields, and administrator actions from frontend permissions.
- Check individual registration, group billing, group members, cart billing, and optional cart attendee forms separately when relevant. Do not generalize one context's fees, fields, quantities, or capacity effects to all contexts.
- Use exact UI status names. Distinguish submission and payment return from successful payment; explain status meaning where it affects the task.
- For automation, verify the trigger, timing, eligible records/statuses, recipients, and repeated-run behavior. Publish the parts needed to configure and understand the feature.
- For payments, distinguish sandbox/live settings, callbacks or webhooks, and the resulting registration/payment status.
- Verify external service instructions against current official documentation. Keep source references and review dates in internal notes. Do not fabricate console screenshots.
- If matching source is unavailable, improve wording without inventing controls or certifying behavior. Record unresolved technical questions internally and continue independent work.
- Preserve explicit owner decisions. Keep suspected implementation defects and investigation notes out of public guides pending resolution; do not silently change accepted behavior based on an incomplete source trace.

Use plain, active English and concise paragraphs. Bold exact UI labels; use code formatting for literal identifiers, filenames, tags, and code. Avoid marketing language, filler, unexplained implementation details, and repeated cautions. Include internal mechanics only when they help an administrator make a decision or diagnose a problem.

## Structure, links, and Grav

Keep one maintained explanation of a workflow and link to it from related pages. Setup pages explain configuration; operations pages explain the action and its effects. Chapter landing pages briefly explain scope and direct readers to useful child pages, without repeating their procedures. Preserve existing useful groupings and child order.

Preserve Grav front matter, template filenames, folder names, routes, anchors, images, downloads, placeholders, and intentional visibility/redirect behavior unless the task explicitly requires a change. Do not remove an asset just because it looks old. Check that links and media still resolve, tables render correctly, literal pipes are escaped, and code fences are balanced.

Keep `AGENTS.md` and `WRITING_GUIDELINES.md` out of the published guide. Do not add them to chapter navigation.

## Review before finishing

- Does the page help an experienced Joomla administrator configure Events Booking without teaching routine Joomla operations?
- Does it explain the meaningful choices, scope, dependencies, and consequences with enough detail for this feature?
- Can repeated instructions, self-evident field descriptions, or empty structure be removed without losing useful guidance?
- Are changed labels and behavior supported by source, current official provider documentation, or an explicit owner decision?
- Are existing work, Grav structure, links, and assets preserved?

Inspect the final diff and run checks appropriate to the changes. Render affected pages in Grav and check representative workflows where available and needed; report unavailable validation honestly. Keep unresolved questions and evidence in internal notes rather than the administrator's setup flow.
