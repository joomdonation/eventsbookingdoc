---
title: 'Use Email Logs'
published: true
---

Use email logging to inspect the message Events Booking attempted to send: recipient, subject, body and message type.

1. Open **Events Booking -> Configuration**, enable **Log Emails** and save.
2. Repeat the action that should send the message. For an online paid event, complete payment if the confirmation depends on payment. An offline submission follows its configured status and email workflow.
3. Open **Events Booking -> Tools -> Emails Log** and find the new entry. Check its recipient, subject and body against the expected message.

| Result | What to check next |
| --- | --- |
| An entry appears | Events Booking reached its sending process. Check any displayed sending warning, the spam folder and your mail provider's delivery logs. The entry alone does not prove successful delivery. |
| No entry appears | Confirm logging was enabled, the action triggers that message, sending is enabled, subject/body are present and the recipient address is valid. Review event overrides and payment status. |

See [Notification Email Doesn't Work](/troubleshootings/notification-email-doesnt-work) for the full diagnostic sequence. When requesting support, include the action and registration/event ID. Logs can contain attendee information; keep them private and use the [Clean Emails Log task](/scheduled-tasks/clean-emails-log) if you need routine retention management.
