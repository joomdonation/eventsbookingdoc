---
title: 'Registration Approved Email'
---

Events Booking uses this email when an administrator or manager changes a registration to **Paid**, for example after receiving a bank transfer. It is separate from the original [registration confirmation](/email-tags/new-registration-email).

Go to **Components -> Events Booking -> Emails & Messages** and search for:

| Recipient | Subject | Body |
| --- | --- | --- |
| Registrant | **Registration Approved Email Subject** | **Registration Approved Email Body** |
| Administrator (optional) | **Admin Registration Approved Email Subject** | **Admin Registration Approved Email Body** |

The keys are `registration_approved_email_subject/body` and `admin_registration_approved_email_subject/body`. In **Tools -> Legacy Emails & Messages**, the messages are on the **Registration Email Messages** tab. Leave the administrator subject empty if that notification is not needed.

Use the registration and event tags in [Common Tags](/email-tags/common-tags). The administrator message also supports `[APPROVAL_USER_USERNAME]`, `[APPROVAL_USER_NAME]`, `[APPROVAL_USER_EMAIL]`, and `[APPROVAL_USER_ID]` to identify the user performing the approval.

For a group booking, approving the billing record does not mean this approval message is sent separately to every member. Test the records and email recipients relevant to your workflow. See [Add/Edit Registrants](/registrants-management/add-edit-registrants) for managing status.
