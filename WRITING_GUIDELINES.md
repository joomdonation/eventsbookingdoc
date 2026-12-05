# Events Booking documentation writing guidelines

## Audience and purpose

Write for experienced Joomla administrators and site builders who are learning Events Booking. They understand Joomla administration, but may not know how this extension organizes events, collects registrations, calculates fees, handles payments, or applies settings.

Help readers choose and configure the feature, understand the consequences, and recognize the expected result. The priorities are clarity, accuracy, and instructions that administrators can easily follow. Shortening is useful only when it serves those goals; reducing word count is not a goal in itself. Preserve useful existing content; leave clear, accurate guidance unchanged when no improvement is needed.

## Assume Joomla knowledge

Assume readers understand routine Joomla operations: selecting checkboxes, using search and filters, saving, publishing, ordering, and using standard toolbar buttons. Brief instructions using these actions are appropriate when they make an Events Booking procedure easy to follow. Keep existing numbered steps that are clear and accurate, even when they include familiar actions. Avoid unnecessary explanations of how standard controls work or exhaustive toolbar tutorials. A short sentence listing available actions is useful orientation. An **Add or Edit a [record]** heading with one sentence explaining how to reach the form is appropriate when it connects the record list to the setup guidance.

Give the Events Booking navigation path once where it helps readers find the feature. Use `->` and exact UI labels, for example **Events Booking -> Setup -> Categories**. Do not repeat the full path in every step or restore removed dashboard quick-icon instructions.

Mention a standard control when it is necessary to complete an extension-specific workflow. Explain unusual effects, dependencies, or limitations even when the action uses a familiar Joomla button. For example, a publication change may affect selection for new events differently from existing assignments; explain verified effects rather than how to click the status icon.

Treat familiar fields such as **Alias**, **Published**, **Access Level**, **Language**, and metadata as known concepts: do not explain how Joomla uses them. On a configuration page, still list them in the field reference with a brief description and any Events Booking-specific effect. In other guides, mention them only when they affect the task.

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
| Configuration page for a record form or settings screen, such as a category | Follow [Configuration pages](#configuration-pages): purpose, concepts, a complete field reference grouped by form tab, and verified behavior. Ordinary record management needs no tutorial. |
| Feature with interacting settings | Prerequisites, a concise setup sequence, scope/override rules, and an example or result check if useful. |
| Payments, registration fees, recurring events, or automation | Separate meaningful workflows; explain triggers, statuses, timing, dependencies, and failure conditions relevant to configuration. |
| Parameter or tag reference | Compact tables grouped by task or actual UI tab; exact syntax, context, and limitations. Link from the setup guide. |
| Troubleshooting | Symptom, likely causes, focused checks, and corrective action or a link to the maintained setup guide. |

A short page can be complete. A complex feature can need several pages. Do not shorten away necessary behavior or expand a simple feature to match the longest guide.

## Configuration pages

A configuration page documents an administrator form or settings screen: a record edit form such as categories, locations, coupons, custom fields, or discounts, or a group of Configuration settings. Readers know how to operate the form. Lead with what they need to configure, then provide a scannable reference for individual fields. [Categories](02.basic-setup/01.categories/docs.md) illustrates this approach; adapt it to the feature rather than copying every section.

For forms with many fields, put a compact main-settings table in the setup section and a **Full Settings Reference** at the bottom, linked from the main table. Include essential content such as **Name**, **Image**, and **Description**, where applicable, alongside consequential extension-specific choices. The main table helps readers configure the record; the full reference supports lookup. Do not limit the main table to unusual fields, or repeat long explanations in both tables. A short form may need only one table.

Group optional overrides into a concise explanation of when to use them and their verified priority and exceptions. Link to the maintained feature guide for details. Avoid ambiguous instructions such as "keep the category defaults"; say which fields to leave empty or unchanged and what values will then be used. Do not assume that every setting follows **Event -> Category -> Global**.

A shorter page is better only when administrators can still find what they need. When a page is too long, cut in this order, and remove field coverage last:

1. Unnecessary explanations of familiar Joomla operations or repetitive toolbar tutorials. Preserve clear, useful numbered procedures, including brief create, search, edit, or save instructions that help readers follow the workflow.
2. Repetition: the same rule explained in full in several places. A short summary or pointer in a field table that supports lookup is not harmful repetition.
3. Generic checklists, such as a **Check the Result** section where success is visible in the form.
4. Long explanations inside table cells. Move them to a behavior section and keep a short pointer in the cell.

A typical configuration page has these parts. Adapt or drop any part that has nothing to say:

1. **Purpose and location.** Two or three sentences: what the record or settings group does, when to use it, and the navigation path. A brief list of available management actions can help. Distinguish it from a Joomla core record only when the distinction resolves a likely setup ambiguity.
2. **Concepts and rules.** Relationships and shared rules that several fields depend on, such as how events use categories or the order of precedence between event, category, and global values. This is the primary location for each rule; elsewhere, summarize it briefly or link here.
3. **Setup and main settings.** Introduce the form with an **Add or Edit** heading where useful. Explain essential content and meaningful choices, using a compact table when appropriate, with a link to the full reference below.
4. **Overrides and consequences.** Explain optional overrides and verified effects that need more than a table cell, such as what happens to related records on unpublishing or deletion. Explain access only where its scope differs in a way readers need to understand. Do not add a **Display Behavior** section merely for generic sorting or familiar Joomla controls.
5. **Full settings reference.** Where separate from the main table, place it after the setup guidance and consequences. Group fields by the exact form tab names, in the order the form shows them. Use brief descriptions and links to the primary explanations.

### Field reference tables

- In the full reference, include every field an administrator can set, including standard fields such as **Name**, **Alias**, **Parent**, and **Published**. Keep familiar metadata descriptions brief. Use exact UI labels from the English language files. Exceptions:
  - Leave out tabs and fields that exist only through a developer customization, such as a custom settings layout or a custom fields definition file. They belong in the developer documentation.
  - For a tab that serves a feature with its own guide, such as **Translation** or **Messages**, summarize its purpose and link to that guide instead of repeating a field table. For message overrides, explain scope and precedence without describing every message again. Retain any configuration exceptions or dependencies needed on this page.
- Keep straightforward descriptions to one short sentence. Do not restate the label; add the Events Booking-specific effect where one exists, for example "Only published categories can be selected for events."
- Where relevant, state the default, what an empty value means, and the condition under which a field or tab appears, such as a Configuration switch, an enabled plugin, or a multilingual site. Fields such as **Name** or **Description** do not need an explanation of every case.
- When a field that administrators use depends on a customization, describe the customization by the feature it provides. Include filenames or code only where the reader needs them to configure it, and keep implementation instructions in the developer documentation.
- For a complex field, give a short description and link to the section that explains it, on the same page or in a maintained guide. Do not repeat that explanation in the table.
- Similar repeated fields, such as numbered reminder subjects and bodies, can share one row.
- Use compact screenshots that support the nearby guidance. Crop unnecessary toolbars, whitespace, large previews, or editor areas where useful; preserve the original and link to the full screenshot when the crop omits useful context.

Trace the relevant code paths when verifying behavior, scope, defaults, or precedence: frontend display, backend operations, email, or scheduled tasks, as applicable. A wording correction does not require tracing every reader. A setting often applies only in some contexts, for example a category layout that a menu item replaces. That context is what readers most often need.

### Other page types

Feature guides, workflows, operations, and troubleshooting pages use a structure suited to their task; see [Scale detail to complexity](#scale-detail-to-complexity). They do not need a full field table. Link to the configuration page's reference instead of copying it.

## Procedures, references, and examples

Use numbered steps for a task done in order, including a worked setup example. Use a table to compare choices or look up fields, not to replace a sequence of steps. End a procedure with the action that applies it, such as saving or publishing. Preserve existing numbered instructions when they are clear and accurate; do not convert them to a paragraph or table merely to shorten the page. Combine actions only when doing so improves readability and leaves the sequence clear. Avoid repeating the same information in a quick setup, a detailed procedure, and a table.

When shortening or rephrasing, preserve the meaning and all useful prerequisites, display conditions, exceptions, scope, and consequences. For example, explaining when a setting appears helps an administrator who cannot find it. Remove such a detail only when it is verified as incorrect, obsolete, or unnecessary for the task; do not omit it simply because the sentence is long.

Use tables to compare options or provide a useful reference. A configuration page has a complete field reference; a feature guide does not need a row for every visible field and should link to that reference instead. Explain common choices first. Keep genuinely useful comprehensive reference material.

Use a small practical example when it clarifies a decision, calculation, assignment, or override. Omit examples that only demonstrate entering a name and saving. Add a check or test section only when success depends on something the configuration form cannot show, such as a payment notification, email delivery, or a scheduled task, and say what could fail without notice. Elsewhere, a brief expected result or worked example beside the setup is enough where it helps, such as for a fee calculation. Do not append a generic "Check the Result" checklist to every page, and do not restore a check section the owner removed.

### Editorial examples

These illustrate writing choices, not verified product behavior or exact UI instructions.

| Avoid | Prefer |
| --- | --- |
| Replacing clear numbered setup steps with a dense paragraph just to reduce length | Keep the steps and improve only wording or details that need correction. |
| "Published: Choose whether the record is published." | Keep the field row, but give the verified Events Booking effect instead of a definition, such as which records can still select it. |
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

Verify same-page links against the heading IDs generated by the rendered Grav page. This site's generated anchors can shorten long headings; do not assume the full heading slug is the anchor. A source-only comparison of links with heading text does not establish that they work in Grav.

Keep `AGENTS.md` and `WRITING_GUIDELINES.md` out of the published guide. Do not add them to chapter navigation.

## Review before finishing

- Does the page help an experienced Joomla administrator configure Events Booking with clear, accurate instructions that are easy to follow?
- Have useful numbered steps and setup details been preserved? Does each shortening or format change improve readability without losing meaning, prerequisites, display conditions, or exceptions?
- Does it explain the meaningful choices, scope, dependencies, and consequences with enough detail for this feature?
- Can repeated instructions, self-evident field descriptions, or empty structure be removed without losing useful guidance? Is each rule explained in one primary location, with brief summaries or pointers elsewhere when needed?
- For a configuration page, does the main guidance include essential content and meaningful choices? Can readers find the remaining fields in a reference under their exact labels and tabs, or follow a clear link for a separately documented feature? Are defaults, empty-value behavior, and display conditions stated where relevant, without repeating familiar Joomla explanations?
- Are changed labels and behavior supported by source, current official provider documentation, or an explicit owner decision?
- Are existing work, Grav structure, links, and assets preserved?

Inspect the final diff and run checks appropriate to the changes. Render affected pages in Grav and check representative workflows where available and needed; report unavailable validation honestly. Keep unresolved questions and evidence in internal notes rather than the administrator's setup flow.
