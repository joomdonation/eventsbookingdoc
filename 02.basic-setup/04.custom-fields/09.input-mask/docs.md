---
title: 'Input Mask'
published: true
taxonomy:
    category: [docs]
---

An input mask guides typing into a fixed format, such as a reference number or a telephone number with a known local format. Events Booking uses [IMask](https://imask.js.org/) for this feature.

A mask controls input formatting. It does not replace **Required**, browser validation, or server-side validation, and it does not guarantee that an incomplete value is acceptable.

## Add a Pattern Mask

1. Go to **Events Booking -> Setup -> Custom Fields** and edit a **Text** field.
2. Enter the pattern in **Input Mask**. Enter only the pattern, without JavaScript code or surrounding quotes.
3. Explain the expected format in **Description** or **Place Holder**.
4. Set **Required** and any validation rules, save, and test the frontend form.

Common pattern characters are `0` for a digit, `a` for a letter, and `*` for any character. Other characters can provide fixed formatting.

| Pattern | Example use |
| --- | --- |
| `000000` | A six-digit reference, such as 123456. |
| `000-000` | A reference displayed as 123-456. |
| `0000 000 000` | A telephone number in a fixed ten-digit local format. |

Choose a mask that matches the real answers you accept. A fixed local phone pattern can prevent international numbers from being entered. Use a more suitable format or leave the mask empty when formats vary.

See [Pattern Masks](https://imask.js.org/guide.html#masked-pattern) for optional sections, escaping, and other pattern features.

## Regular Expression Masks (Advanced)

Events Booking treats a value beginning and ending with **/** as a JavaScript regular expression. For example:

`/^[0-9]{0,6}$/`

This allows up to six digits while the user types. The expression must accept intermediate values, including an empty value; an expression requiring all six digits immediately can prevent normal typing. Use a separate rule such as `length:6` in **Server Validation Rules**, together with **Required** if needed, to enforce the completed length.

Enter the expression with the surrounding slashes and without trailing flags. Other entries are treated as pattern strings. See [IMask Guide](https://imask.js.org/guide.html#masked-base) for regular expression behavior.

## Check the Result

Test typing, pasting, deleting, and submitting both a complete and an incomplete answer. Confirm how separators appear in the saved answer. Repeat on individual and group forms where the field is used.

See [Client-side Validation](/basic-setup/custom-fields/validate-field-data-client-side) for immediate feedback and [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side) for rules applied to the submitted answer.
