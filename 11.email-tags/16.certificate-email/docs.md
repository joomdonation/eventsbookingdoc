---
title: 'Certificate Email'
published: true
---

Events Booking uses this message when an administrator or manager sends certificates from registrants management. It sends the generated certificate PDF as an attachment to the registration's email address.

Go to **Components -> Events Booking -> Emails & Messages** and search for **Certificate Email Subject** (`certificate_email_subject`) and **Certificate Email Body** (`certificate_email_body`). Both must be filled in. In **Tools -> Legacy Emails & Messages**, these are on the **Registration Email Messages** tab.

## Supported Tags

Use the registration and event tags in [Common Tags](/email-tags/common-tags), for example `[FIRST_NAME]`, `[EVENT_TITLE]`, and `[EVENT_DATE]`.

See [Certificates](/advanced-features/certificates) for setup and eligibility, and [Send Certificates](/registrants-management/send-certificates) for the sending procedure. Test with an eligible registration and check both the email and the attached PDF.

A certificate attached to a scheduled event reminder uses that reminder's message, not **Certificate Email Subject/Body**. See [Reminder Email](/email-tags/reminder-email).
