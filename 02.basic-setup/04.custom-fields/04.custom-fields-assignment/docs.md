---
title: 'Custom Fields Assignment'
taxonomy:
    category:
        - docs
published: true
---

Use these examples after choosing the site's [Field Assignment Options](/basic-setup/custom-fields/field-assignment-options). They control **which events** use a field; **Display In** separately controls who answers it.

## Assign by Category or Event

Edit a field in **Events Booking -> Setup -> Custom Fields**. With **Only Categories**, select **All Categories** or specific categories in the field's **Category** setting. With **Only Events**, choose **All Events**, **All Selected Events**, or **Exclude Selected Events** in **Field Assignment** and select the relevant **Events**.

For example, assign **Dietary Requirements** to all events and **Laptop Operating System** only to practical training events.

## Combine Categories and Events

These combinations apply when **Custom Fields Assignment** is **Both**. The editor's label is **Category**, even though several categories can be selected.

| Intended result | Category | Field Assignment | Events |
| --- | --- | --- | --- |
| All events | All Categories | All Events | Not needed |
| All except selected events | All Categories | Exclude Selected Events | Select events to exclude. |
| Events in selected categories | Select categories. | All Selected Events | Leave empty. |
| Selected categories, except specific events | Select categories. | Exclude Selected Events | Select events to exclude. |
| Selected events only | Leave empty; remove All Categories. | All Selected Events | Select events to include. |
| Selected categories plus other events | Select categories. | All Selected Events | Select additional events to include. |

For example, to ask about **Equipment Requirements** for all **Workshops** except one online workshop, select **Workshops**, choose **Exclude Selected Events**, and select the online workshop in **Events**.

A new field has no category selected. If you save it with **Category** empty and **All Events**, it is not assigned to any event. Select **All Categories** to show it everywhere.

Category matches and directly selected events combine. Exclusions remove the field even when the event's category matches. Saving specific categories with **All Events** automatically adjusts the event assignment so the field can remain restricted to those categories; reopen the field to review the saved settings.

**Exclude Selected Events** is unavailable when shopping cart is activated. Use positive category/event assignments instead, and reassign any existing field that used an exclusion.

## Check the Assignment

1. Publish the field and choose an appropriate [Display In](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers) value.
2. Open registration for an event that should include it, then another that should not.
3. For category assignments, also test an event using the category under **Additional Categories**. Test a child-category event separately if relying on parent-category inheritance.
4. Test an excluded event even if its category matches.
5. For shopping cart checkout, test each event alone and then together. On the billing form, a field matching any event in the cart appears. If **Collect Members Information In Shopping Cart** is enabled, check that each event's attendee forms show only that event's fields. See [Assignment with Shopping Cart](/basic-setup/custom-fields/field-assignment-options#assignment-with-shopping-cart).

If the result differs from your plan, check the assignment mode, then reopen the field and review the saved category and event selections.
