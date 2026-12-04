---
title: 'Custom Fields'
taxonomy:
    category:
        - docs
media_order: fields.png
---

Registration custom fields control the information people enter when booking an event. Use them for attendee details, billing information, dietary requirements, workshop choices, and optional paid extras.

These differ from [event custom fields](/basic-setup/events/event-custom-fields). An event field stores information about the event, such as its speaker. A registration field stores information supplied by the registrant, such as their dietary requirements.

Events Booking creates these **core fields** during installation: **First Name**, **Last Name**, **Organization**, **Address**, **Address2**, **City**, **State**, **Zip**, **Country**, **Phone**, **Fax**, **Email**, and **Comment**. Edit existing fields before adding new ones that collect the same information.

## Open Custom Fields

Open the management page in either of these ways:

1. Go to **Components -> Events Booking -> Custom Fields**.
2. From an Events Booking page, go to **Setup -> Custom Fields**.

![Custom Fields Management](fields.png)

## Plan Your Registration Form

Before creating fields, decide:

1. **What you need to collect.** Keep the form short and require an answer only when necessary.
2. **Which events need each field.** Share common fields across all events, then assign specialized questions to selected events or categories.
3. **Who should answer.** Collect billing information from the person making the booking and attendee information from each participant.
4. **Whether an answer changes the price or has limited availability.** Configure fees and option quantities separately from display settings.

For example, collect **Company Name** once from the group organizer, but collect **Dietary Requirements** for each attendee. Shopping cart checkout has a shared billing form and can also collect attendee details for each place booked when **Collect Members Information In Shopping Cart** is enabled. See [Display In](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers) for the exact form choices.

## Manage Existing Fields

- **Change a label:** open the field, change **Title**, and save. Keep **Name** unchanged after collecting registrations or using the field in formulas or integrations. Core field names are read-only.
- **Show or hide a field:** change its **Published** status. The core **Email** field is protected from unpublishing.
- **Require an answer:** set **Required** to **Yes** or **No**.
- **Add a field:** click **New**, configure it, and click **Save & Close**.
- **Change the order:** sort by the ordering column, then drag the ordering handles. Check the frontend after reordering, especially when using headings or conditional fields.

Prefer unpublishing a custom field when you no longer need it. Deleting a custom field also deletes its stored custom field answers. Core field definitions cannot be deleted.

## Setup Guides

- [Supported Field Types](/basic-setup/custom-fields/field-types) - Choose an input, selection list, upload, heading, or message.
- [Field Assignment Options](/basic-setup/custom-fields/field-assignment-options) - Choose category assignment, event assignment, or both for your site.
- [Add New Custom Field](/basic-setup/custom-fields/add-new-custom-field) - Create a field, choose its forms, and set up conditional questions.
- [Custom Fields Assignment](/basic-setup/custom-fields/custom-fields-assignment) - Apply common assignment combinations, including exclusions.
- [Custom Fee Fields](/basic-setup/custom-fields/custom-fee-fields) - Charge for extras or calculate fees from entered quantities.
- [Custom Field Quantity](/basic-setup/custom-fields/custom-field-quantity) - Limit the number of saved selections for each option.
- [Validate Field Data - Client Side](/basic-setup/custom-fields/validate-field-data-client-side) - Give immediate feedback in the browser.
- [Validate Field Data - Server Side](/basic-setup/custom-fields/validate-field-data-server-side) - Check submitted answers before accepting them.
- [Input Mask](/basic-setup/custom-fields/input-mask) - Guide typing into a specific format.

## Check the Result

Open a frontend registration form as a visitor and check the order, labels, required answers, and defaults. Test every workflow your site offers, including at least two group members and several events together for shopping cart checkout. Complete a test registration, then check the saved answers in Registrants management.

If a field is missing, check **Published**, **Access**, its event/category assignment, **Display In**, and dependencies. If waiting lists are enabled, also check **Show On Registration Type**.
