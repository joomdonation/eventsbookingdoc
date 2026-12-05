---
title: 'Conditional Text'
published: true
routes:
    default: "/emails-messages/conditional-text"
    aliases:
        - "/basic-setup/conditional-text"
taxonomy:
    category: [docs]
---

Conditional text shows part of an email, thank-you message, or invoice only when a registration value matches your condition. For example, include bank transfer instructions for an offline payment or additional information for a selected registration option.

This controls message output. It does not change registration eligibility, pricing, payment status, or [registration field dependencies](/basic-setup/custom-fields/add-new-custom-field).

## Syntax

```text
{ebShowText [TAG][OPERATOR][VALUE_TO_COMPARE]}Text to display when the condition is true.{/ebShowText}
```

Replace `[TAG]` with a placeholder supported by the message or document you are editing. Keep its square brackets. Replace `[OPERATOR]` and `[VALUE_TO_COMPARE]` with the actual operator and comparison value, without brackets. Tags are replaced before the condition is evaluated.

| Operator | Meaning |
| --- | --- |
| `=` | Equals. |
| `~` | Does not equal. |
| `>` or `gt` | Greater than. |
| `<` or `lt` | Less than. |
| `@` | Contains the specified text. |

Comparisons are case-sensitive. Because tags are replaced first, the inserted value must not itself contain `=`, `~`, `>`, `<`, `@`, or the letters `gt` or `lt`: the first of these is read as the operator. For example, a value such as **Adult** or **Default**, or an email address, cannot be used on the left side of a condition reliably.

Use `gt` and `lt` in a visual editor if it changes angle brackets into HTML. The comparison uses the replaced value, so use an unformatted numeric tag when comparing amounts rather than text containing a currency symbol.

## Payment Method Examples

Use the internal payment plugin name, not its customer-facing title:

```text
{ebShowText [PAYMENT_METHOD_NAME]=os_offline}Please pay by bank transfer using your registration reference.{/ebShowText}

{ebShowText [PAYMENT_METHOD_NAME]~os_offline}Thank you for choosing another payment method.{/ebShowText}
```

These compare the exact name `os_offline`. If you have duplicated offline methods with different internal names, use their actual names for separate instructions, or a contains condition for shared instructions:

```text
{ebShowText [PAYMENT_METHOD_NAME]@os_offline}We will approve your booking after receiving your offline payment.{/ebShowText}
```

## Registration Status Examples

```text
{ebShowText [PUBLISHED]=0}Your registration is pending.{/ebShowText}
{ebShowText [PUBLISHED]=1}Your registration is confirmed.{/ebShowText}
{ebShowText [PUBLISHED]=2}Your registration has been cancelled.{/ebShowText}
```

The stored values are **0** for Pending, **1** for Paid, **2** for Cancelled, **3** for Waiting List, and **4** for Waiting List Cancelled. On a free event, the approved status does not mean money was collected.

## Name and Custom Field Examples

```text
{ebShowText [FIRST_NAME]=Tuan}Hello Tuan.{/ebShowText}

{ebShowText [NAME_OF_FIELD]=Yes}Include the information for customers who selected Yes.{/ebShowText}
```

For a registration custom field named `name_of_field`, use `[NAME_OF_FIELD]`. Match the value actually inserted by that field. A multi-selection field may return several values rather than one exact word.

Blocks can contain several lines:

```text
{ebShowText [FIRST_NAME]=Tuan}
This text appears when the first name is Tuan.
{/ebShowText}

{ebShowText [PUBLISHED]=0}
Please follow the payment instructions to complete your booking.
{/ebShowText}
```

Use separate blocks for separate conditions. Nested blocks and compound expressions such as AND/OR are not supported by this syntax.

## Add and Test a Condition

1. Open the relevant message in **Events Booking -> Setup -> Emails & Messages**, or the invoice format in **Events Booking -> Configuration -> Invoice Settings**.
2. Insert the block, preserving the opening and closing syntax. Use tags supported by that specific output; see [Email Tags](/email-tags).
3. Save and generate the actual email, completion page, or invoice with a matching test registration.
4. Repeat with a nonmatching registration to confirm the text is omitted.

If text is missing, first verify the tag's output without the condition. Check the exact payment name or field value and inspect the editor's HTML/source view for changed brackets or inserted markup. A tag supported in a group member email is not necessarily available in a billing message or shared cart output.
