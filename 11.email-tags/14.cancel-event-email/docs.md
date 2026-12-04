---
title: 'Cancel Event Email'
published: true
---

When an administrator cancels an event, Events Booking can email the registrants affected by that cancellation. The recipients are records which were **Paid**, or **Pending** with an offline payment method, including group member records with valid email addresses. This message is different from cancelling just one registration.

Go to **Components -> Events Booking -> Emails & Messages** and search for **Event Cancel Email Subject** (`event_cancel_email_subject`) and **Event Cancel Email Body** (`event_cancel_email_body`). In **Tools -> Legacy Emails & Messages**, these are on the **Registration Email Messages** tab.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags). Registration fields refer to the recipient's record, so `[FIRST_NAME]` can differ between group members.

Explain the cancellation and any next steps, such as whom to contact about payment. Email wording does not itself issue a refund. See [Cancel Event](/basic-setup/events/cancel-event) for the event cancellation procedure and [Refund Registration](/registrants-management/refund-registration) for refunds.

Use a test event with sample registrants to check recipients and message content before cancelling a real event.
