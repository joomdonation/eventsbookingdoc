---
title: 'Create Confirm Email Field'
visible: true
---

To ask the booking person to re-enter the main email address, create a registration custom field with these settings:

| Setting | Value |
| --- | --- |
| **Name** | `confirm_email` |
| **Title** | **Confirm Email**, or your preferred wording. |
| **Field Type** | **Text** |
| **Required** | **Yes** |
| **Validation Rules** | `validate[required,equals[email]]` |

Set **Required** and **Data Type Validation** before editing **Validation Rules**, because changing those controls can regenerate the rule. Assign the field to the same events and billing/individual forms as the main email field, and publish it.

The `equals[email]` rule compares the answer with the input whose ID is `email`. Member forms can use different input IDs, so do not assume the same literal rule will work for every attendee form. See [Client-side Validation](/basic-setup/custom-fields/validate-field-data-client-side) and [Display In](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers).

Test matching, mismatching and blank values on every form where the field appears. This is a browser-side check; use [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side) for requirements that must also be enforced on submitted data.
