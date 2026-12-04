---
title: 'Field Assignment Options'
taxonomy:
    category:
        - docs
published: true
media_order: 'field-assignment-options.png,field-assignment-only-categories.png,field-assignment-only-events.png,field-assignment-both.png'
---

Field assignment determines **which events** use a registration field. **Display In** separately determines **which registration forms** show it. Configure both.

Go to **Events Booking -> Configuration**, open the **General** tab, and find **Custom Fields Assignment**. Choose **Both** (the default), **Only Categories**, or **Only Events**, then save Configuration before editing fields.

![Field Assignment Options](field-assignment-options.png "field-assignment-options")

## Only Categories

Choose **Only Categories** when events in the same category share questions. In each field's **Category** setting, select **All Categories** or the categories that need it.

For example, assign **Experience Level** to **Training Courses** so events assigned to that category can use the same question. An event's main and additional categories are considered.

![Field Assignment Only Categories](field-assignment-only-categories.png "field-assignment-only-categories")

## Only Events

Choose **Only Events** when each event needs its own questions. The editor provides **Field Assignment** and **Events**:

- **All Events:** use the field for every event.
- **All Selected Events:** use it only for the events selected in **Events**.
- **Exclude Selected Events:** use it for all events except those selected in **Events**. This option is unavailable with shopping cart registration.

![Field Assignment Only Events](field-assignment-only-events.png "field-assignment-only-events")

## Both

Choose **Both** for shared category questions plus event-specific additions or exclusions. The editor shows both **Category** and **Field Assignment**.

Category and selected-event assignments combine: a field can appear because its category matches **or** because the event is selected directly. An explicit event exclusion takes precedence. Both category and event do not have to match.

![Field Assignment Both](field-assignment-both.png "field-assignment-both")

See [Custom Fields Assignment](/basic-setup/custom-fields/custom-fields-assignment) for exact combinations. Remove **All Categories** when restricting a field to a few selected events.

## Related Settings

- **Use Custom Fields From Parent Categories:** when enabled, fields assigned to a parent category are also available to events in its child categories in individual and group registration. Otherwise, assign fields to the event's actual categories. This setting is offered only when the assignment mode uses categories and shopping cart is not activated.
- **Use Custom Fields From Parent Event:** when enabled, child events use the parent event's field assignments in individual and group registration, and on shopping cart attendee forms.

## Assignment with Shopping Cart

In shopping cart checkout, the billing form includes every eligible field that matches **any** event in the cart. Attendee forms, when enabled, are built separately for each event, so each one shows only the fields matching that event.

For billing fields, assign the booked events or their categories directly; parent-category and parent-event inheritance do not add fields to the cart billing form. **Exclude Selected Events** is not offered when shopping cart is activated. If you enabled the cart on an existing site, reopen any field that used an exclusion and assign it again. See [Display In](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers) for which forms each field can appear on.

## Changing the Mode

Changing the assignment mode affects field selection across the site. Review existing fields and test representative events after changing it.
