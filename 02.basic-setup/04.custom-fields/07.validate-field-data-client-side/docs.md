---
title: 'Validate Field Data - Client Side'
media_order: client-validation-rules.png
taxonomy:
    category: [docs]
---

Client-side validation checks answers in the browser and helps registrants correct mistakes before submitting. Events Booking uses [jQuery Validation Engine](https://github.com/posabsolute/jQuery-Validation-Engine#validators).

Use it for immediate feedback, and add [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side) for requirements that must also be checked when the form is submitted. An [Input Mask](/basic-setup/custom-fields/input-mask) guides typing but does not replace either check.

## Configure a Rule

1. Go to **Events Booking -> Setup -> Custom Fields** and edit the field.
2. Set **Required** to **Yes** or **No**.
3. Choose **Data Type Validation** to generate **Validation Rules**.
4. Review the generated rule and replace sample lengths, numbers, dates, or field names with your actual requirements. For example, **Max Number Characters** starts at 12, **Past Date** and **Future Date** use the current date, and **Equals** contains the placeholder **FIELD_NAME**. For **Max Integer**, also check the square brackets: the generated rule can contain one closing bracket too many, so make it match the example in the table below.
5. Save the field and test both accepted and rejected answers on the frontend.

Changing **Required** or **Data Type Validation** regenerates **Validation Rules** and can replace manual edits. Make those selections before customizing the rule, then review it again after any later changes.

## Rule Syntax

Wrap rules in `validate[...]` and separate them with commas. For example:

- `validate[required,custom[email]]` requires an email address.
- `validate[required,custom[integer],min[10]]` requires an integer greater than or equal to 10.
- `validate[required,custom[integer],min[-5]]` requires an integer greater than or equal to -5; -6 fails.

For an optional field, set **Required** to **No** and omit `required` from the rule. Use **Validation Error Message** for a custom message; **[FIELD_NAME]** inserts the field's title.

![Client Side Validation Settings](client-validation-rules.png)

## Supported Validation Rules

Each example below is a complete **Validation Rules** value. Add `required,` immediately after `validate[` if a nonempty answer is also necessary, or use the **Required** setting before editing the rule.

| Data Type Validation choice | Example rule | Accepted answer |
| --- | --- | --- |
| Integer Number | `validate[custom[integer]]` | An integer. |
| Number | `validate[custom[number]]` | A number, including a decimal. |
| Email | `validate[custom[email]]` | An email address. |
| Url | `validate[custom[url]]` | A URL. |
| Phone | `validate[custom[phone]]` | A value matching the library's phone format. Test the international formats you accept. |
| Date | `validate[custom[date]]` | A date in **Date Picker Format**. |
| Past Date | `validate[custom[date],past[17/01/2025]]` | A date on or before the specified boundary. Match the configured date format. |
| Future Date | `validate[custom[date],future[17/01/2025]]` | A date on or after the specified boundary. Match the configured date format. |
| Ipv4 | `validate[custom[ipv4]]` | An IPv4 address. |
| Ipv6 | `validate[custom[ipv6]]` | An IPv6 address. |
| Min Number Characters | `validate[minSize[6]]` | At least 6 characters. |
| Max Number Characters | `validate[maxSize[6]]` | At most 6 characters. |
| Min Integer | `validate[custom[integer],min[6]]` | An integer greater than or equal to 6. |
| Max Integer | `validate[custom[integer],max[6]]` | An integer smaller than or equal to 6. |
| Min Selected Checkboxes | `validate[minCheckbox[2]]` | At least 2 selected checkboxes. |
| Max Selected Checkboxes | `validate[maxCheckbox[2]]` | At most 2 selected checkboxes. |
| Only Number and Space characters | `validate[custom[onlyNumberSp]]` | Digits and spaces. |
| Only Letter and Space characters | `validate[custom[onlyLetterSp]]` | Letters and spaces, as defined by the loaded validation library. |
| Only Letter and Number characters, No Space | `validate[custom[onlyLetterNumber]]` | Letters and digits without spaces. |
| Equals | `validate[equals[email]]` | A value matching the input with ID **email**. |

The **Required** setting adds the `required` rule, for example `validate[required]`. The number, size, and checkbox examples above use sample limits; replace them with your own.

For date boundaries, the generated rule contains a fixed date. Replace it with the date you intend to enforce and use **Date Picker Format**. Do not assume that the date stored in the rule automatically advances each day.

For **Equals**, a field named **confirm_email** can use `validate[required,equals[email]]` to require re-entry of the main email address. Use the target input's ID, and test separately on group member forms, where input IDs can differ.

## Check the Result

For a minimum of 10, test 9, 10, and 11. For a maximum of 6 characters, test 5, 6, and 7 characters. Also test blank answers, pasted values, checkbox combinations, and conditional fields while hidden and visible. Repeat on each form where the field is used.

For a quantity or amount with business limits, configure matching server rules as described in [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side).
