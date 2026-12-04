---
title: 'Common Tags'
published: true
---

Tags insert saved event and registration values into messages. Write them in uppercase inside square brackets, for example `[FIRST_NAME]` or `[EVENT_TITLE]`. Keep the spelling and brackets intact.

**Tags depend on the message being sent.** Use this reference for emails which build a full registration context, including the main registration, approval, cancellation, waiting list, reminder, and certificate emails. Check the individual email guide for exceptions and additional tags.

| Message context | Which reference to use |
| --- | --- |
| Registration or billing contact | The sections below. Custom field values come from the relevant registration form. |
| Group member confirmation | The dedicated list in [New Registration Email](/email-tags/new-registration-email#email-send-to-group-members). Member names and answers differ from billing details. |
| Remaining payment confirmation | [Remaining Payment Email](/email-tags/deposit-payment-email): a separate payment-specific tag set. |
| Remaining payment reminder | [Remaining Payment Reminder Email](/email-tags/deposit-payment-reminder-email): `[AMOUNT]` means the unpaid balance. |
| Event submission, approval, or update | The corresponding guide: these messages describe an event and its creator, not a registration. |

A supported tag can be empty when its value does not exist. Inserting a download or payment link does not change the recipient's eligibility. Test the actual message and link in the workflow you use.

## Event Information Tags

| Tag | Content |
| --- | --- |
| `[EVENT_ID]`, `[EVENT_TITLE]`, `[ALIAS]` | Event ID, title, and alias. |
| `[PRICE_TEXT]` | Event's price text. |
| `[EVENT_DATE]`, `[EVENT_END_DATE]` | Formatted start and end dates, including time where configured. The end date is empty if unset. |
| `[EVENT_DATE_DATE]`, `[EVENT_END_DATE_DATE]` | Date-only values. |
| `[EVENT_DATE_TIME]`, `[EVENT_END_DATE_TIME]` | Time-only values. |
| `[CANCEL_BEFORE_DATE]` | Cancellation deadline. Use it for events with a deadline set. |
| `[CUT_OFF_DATE]` | Registration cut-off date. Use it for events with a cut-off date set. |
| `[SHORT_DESCRIPTION]`, `[DESCRIPTION]` | Event descriptions; these may include HTML. Use them in the body rather than a plain-text subject. |
| `[EVENT_CAPACITY]` | Configured event capacity. |
| `[TOTAL_REGISTRANTS]` | Current capacity count when available to the message. |
| `[AVAILABLE_PLACE]` | Capacity minus the current count, for an event with a capacity limit and a supplied count. Empty for unlimited capacity. |
| `[INDIVIDUAL_PRICE]` | Formatted event price. |
| `[EVENT_LINK]` | Public event link in registration emails. Event submission/approval/update emails use their own editing links. |

`[TOTAL_REGISTRANTS]` and `[AVAILABLE_PLACE]` require a current event count. They are available in the normal registration-email context, but are not a promise that every event notification supplies a count. They describe availability when the email is generated and do not reserve places.

## Category Information

| Tag | Content |
| --- | --- |
| `[MAIN_CATEGORY_NAME]` | Main category name. |
| `[MAIN_CATEGORY_DESCRIPTION]` | Main category description. |
| `[CATEGORY_NAME]` | Names of the event's categories, separated by commas. |
| `[CATEGORY_LINK]` | Link to the main category on the frontend. |

## Location Information

| Tag | Content |
| --- | --- |
| `[LOCATION_NAME]` | Location name. |
| `[LOCATION_ADDRESS]` | Location address. |
| `[LOCATION_DESCRIPTION]` | Location description. |
| `[LOCATION]` | Location name/address linked to its map. |
| `[LOCATION_NAME_ADDRESS]` | Location name and address without a link. |

Location values are empty when the event has no location.

## Event Creator Information:

- `[EVENT_CREATOR_NAME]`
- `[EVENT_CREATOR_USERNAME]`
- `[EVENT_CREATOR_EMAIL]`
- `[EVENT_CREATOR_ID]`

These refer to the event creator, rather than the registrant or email recipient.

## Event Custom Fields Information

For an enabled event custom field, use its name in uppercase: a field named `field_speaker` uses `[FIELD_SPEAKER]`, and `field_hours` uses `[FIELD_HOURS]`. This is different from the registration fields filled in by attendees.

## Speakers Information

`[SPEAKERS]` inserts speaker names separated by commas, where the event has speakers.

## Registration Information

| Tag | Content |
| --- | --- |
| `[REGISTRATION_DETAIL]` | Formatted registration details. A group billing email describes the booking; a cart billing email can describe multiple events. Use in the body. |
| `[COUPON_CODE]` | Coupon used for the registration, if any. |
| `[USER_ID]`, `[USERNAME]` | Linked Joomla account; the username is empty for a guest. |
| `[NAME]` | First and last name on the registration. |
| `[GROUP_MEMBERS_NAMES]` | Comma-separated member names for a group billing record; otherwise the registrant's name. |
| `[GROUP_MEMBERS]` | Member details for a group billing record when member information is collected. Use in the body. |
| `[NUMBER_REGISTRANTS]` | Number of places represented by the registration. |
| `[INVOICE_NUMBER]` | Formatted invoice number, where assigned. |
| `[TRANSACTION_ID]` | Registration payment transaction ID. |
| `[REGISTRANT_ID]`, `[ID]` | Registration record ID. |
| `[DATE]` | Current date when the message is generated. |
| `[PAYMENT_DATE]` | Recorded payment date, if present. |
| `[REGISTER_DATE]`, `[REGISTER_DATE_TIME]` | Registration date, without or with time. |
| `[PAYMENT_METHOD]` | Payment method title. |
| `[PAYMENT_METHOD_NAME]` | Payment plugin name, such as `os_paypal` or `os_offline`. |
| `[REGISTRATION_STATUS]` | Text for Pending, Paid, Cancelled, or Waiting List. |
| `[PAYMENT_STATUS]` | Partial Payment, Deposit Paid, or Full Payment. |
| `[PUBLISHED]` | Numeric registration status: 0 Pending, 1 Paid, 2 Cancelled, 3 Waiting List, 4 Waiting List Cancelled. |
| `[SUBSCRIBE_NEWSLETTER]` | Text indicating whether the registrant opted into the newsletter. |

Status values describe the stored registration. **Paid** may also be used for a free registration; a completion email is not proof that money was collected.

## Custom Fields Data

Use a registration field's name in uppercase, for example `[FIRST_NAME]`, `[LAST_NAME]`, `[EMAIL]`, or `[ADDRESS]`. Fields depend on the event, registration type, and form assignment. An answer not collected for that record cannot be supplied by adding its tag to the email.

A billing email uses billing answers. A message sent for an attendee record uses that record's available answers. Collecting attendee information in the shopping cart does not make every attendee answer a billing-field tag; use the booking details and check the resulting email.

## Payment Amount Data

These meanings apply to the full registration context. The [remaining payment confirmation](/email-tags/deposit-payment-email) and [balance reminder](/email-tags/deposit-payment-reminder-email) have their own amount meanings.

| Tag | Content |
| --- | --- |
| `[REGISTRATION_RATE]` | Registration rate. |
| `[TAX_RATE]` | Registration tax rate. |
| `[TOTAL_AMOUNT]` | Amount before discount and tax are applied. |
| `[TOTAL_AMOUNT_MINUS_DISCOUNT]` | Total amount minus discount. |
| `[DISCOUNT_AMOUNT]` | Discount amount. |
| `[TAX_AMOUNT]` | Tax amount for the registration. |
| `[LATE_FEE]` | Late fee, if any. |
| `[PAYMENT_PROCESSING_FEE]` | Registration payment processing fee. |
| `[AMOUNT]` | Final registration total, including applicable adjustments; not necessarily the amount paid so far. |
| `[DEPOSIT_AMOUNT]` | Deposit amount while the registration uses partial payment; zero when full payment is recorded. |
| `[DUE_AMOUNT]` | Remaining balance for partial payment; zero when full payment is recorded. |

Cart billing messages can show totals across the booking. Check group and cart examples if you need a per-person or per-event breakdown.

## Links

| Tag | Content |
| --- | --- |
| `[CANCEL_REGISTRATION_LINK]` | Cancellation link when cancellation is enabled for the event. The cancellation conditions still apply. |
| `[DEPOSIT_PAYMENT_LINK]` | Link to pay the remaining balance. |
| `[PAYMENT_LINK]` | Link to pay for an existing registration, including a payment request where appropriate. |
| `[DOWNLOAD_CERTIFICATE_LINK]` | Certificate download link; certificate eligibility is checked when opened. |
| `[DOWNLOAD_TICKET_LINK]` | Ticket download link; ticket eligibility is checked when opened. |
| `[DOWNLOAD_INVOICE_LINK]` | Invoice download link; the recipient's access and invoice availability still apply. |

These tags supply URLs. In an HTML body, add them as link targets with meaningful text, such as **Download your ticket**. Keep personal registration links private.

## Ticket Types Data

For registrations using ticket types:

- `[TICKET_TYPES]`: the selected types and quantities.
- `[TICKET_TYPES_TABLE]`: a table of selected types and quantities, for use in the body.

See [Ticket Types](/plugins/ticket-types) for setup. Test the actual message for your ticket and group workflow.

## Reusable Custom Tags

For fixed text used across messages, open **Events Booking -> Configuration -> Common Tags**. Add a **Name** such as `COMPANY_NAME` and a **Value** such as your business name, then use `[COMPANY_NAME]` in a message which supports configured common tags. Choose a distinct name so it does not replace a built-in tag such as `[EVENT_TITLE]` or `[FIRST_NAME]`.

## Check a Message

Save your subject and body, trigger the relevant action with a test registration, and inspect the received email. Check names, amounts, dates, links, and translations. If needed, enable **Configuration -> Log Emails** and inspect **Tools -> Emails Log**. Logging generated content does not establish mailbox delivery.
