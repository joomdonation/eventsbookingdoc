---
title: 'User Registration Cancel Email'
published: true
---

When a registrant cancels through their cancellation link, Events Booking can send a confirmation to them and a separate notification to administrators. Enable the [cancellation feature](/basic-setup/enable-cancel-registration) first.

## Choose the Correct Message

Go to **Components -> Events Booking -> Emails & Messages** and search for the following message titles or keys. The **Cancel Registration Messages** tab is available in **Tools -> Legacy Emails & Messages**.

| Recipient | Subject | Body |
| --- | --- | --- |
| Registrant | **Registration Cancel Confirmation Email Subject** (`registration_cancel_confirmation_email_subject`) | **Registration Cancel Confirmation Email Body** (`registration_cancel_confirmation_email_body`) |
| Administrator | **Registration Cancel Notification Email Subject** (`registration_cancel_email_subject`) | **Registration Cancel Notification Email Body** (`registration_cancel_email_body`) |

The administrator notification follows the applicable **Notification Emails** and event-creator notification settings.

## Waiting List Cancellations

Cancelling a waiting list entry uses different messages:

| Recipient | Subject | Body |
| --- | --- | --- |
| Waiting list applicant | **Waiting List Cancel Confirmation Email Subject** | **Waiting List Cancel Confirmation Email Body** |
| Administrator | **Waiting List Cancel Notification Email Subject** | **Waiting List Cancel Notification Email Body** |

These are in the **Waiting List Messages** group in the legacy interface.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags). The registration values belong to the person cancelling; for example, `[FIRST_NAME]`, `[EVENT_TITLE]`, and `[REGISTRATION_DETAIL]`.

Test a cancellation and check both messages. Cancelling from registrants management uses the separate [Admin Cancel Registration Email](/email-tags/admin-cancel-registration-email).
