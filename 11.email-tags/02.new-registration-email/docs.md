---
title: 'New Registration Email'
---

Events Booking can send a registration confirmation to the person making the booking and a separate notification to administrators. Delivery depends on **Send Notification Emails**, the payment method, and registration status; a return from a payment page alone does not establish payment success.

## Registration Email

Go to **Components -> Events Booking -> Emails & Messages** and search for these message titles or keys:

| Recipient / situation | Subject | Body |
| --- | --- | --- |
| Administrator | **Admin Email Subject** (`admin_email_subject`) | **Admin Email Body** (`admin_email_body`) |
| Registrant, pending offline payment | **User Email Subject** (`user_email_subject`) | **User Email Body (Offline Payment)** (`user_email_body_offline`) |
| Registrant, other registration confirmation | **User Email Subject** (`user_email_subject`) | **User Email Body** (`user_email_body`) |

In **Tools -> Legacy Emails & Messages**, these are on the **Registration Email Messages** tab. Additional offline payment methods can have their own body messages. Use the applicable one for method-specific bank or cash instructions.

Use the registration and event tags in [Common Tags](/email-tags/common-tags), such as `[FIRST_NAME]`, `[EVENT_TITLE]`, and `[REGISTRATION_DETAIL]`. For group or cart billing, the contact fields identify the person making the booking. `[REGISTRATION_DETAIL]` provides the formatted booking breakdown.

Supported event and main-category message overrides can replace the shared message. See [Emails & Messages](/basic-setup/emails-messages) for editing and override guidance. For a pending offline booking, explain how to pay and what happens before approval. When an administrator later marks a registration paid, the separate [Registration Approved Email](/email-tags/registration-approved-email) is used.

## Email send to group members

To send a confirmation to each group member, enable **Send Confirmation Email To All Group Members** in Configuration and collect valid member email addresses. Configure **Group Member Email Subject** (`group_member_email_subject`) and **Group Member Email Body** (`group_member_email_body`). Both must be filled in.

The member message has its own context. Use these tags instead of assuming that the full billing tag list is copied to each member:

| Tag | Content |
| --- | --- |
| `[FIRST_NAME]`, `[LAST_NAME]`, `[EMAIL]`, and other collected member field names | This member's answers. |
| `[ID]` | This member's registration ID. |
| `[MEMBER_DETAIL]` | This member's formatted details. |
| `[REGISTRATION_DETAIL]` | The billing registration's booking details. |
| `[GROUP_BILLING_FIRST_NAME]`, `[GROUP_BILLING_LAST_NAME]`, `[GROUP_BILLING_EMAIL]` | Contact details of the billing person. |
| `[PAYMENT_METHOD]`, `[PAYMENT_METHOD_NAME]`, `[TRANSACTION_ID]` | Payment information inherited from the billing registration. |
| `[DATE]`, `[REGISTER_DATE]` | Message/current date and registration date. |
| `[EVENT_ID]`, `[EVENT_TITLE]`, `[EVENT_DATE]`, `[EVENT_END_DATE]` | Event details. |
| `[EVENT_DATE_DATE]`, `[EVENT_DATE_TIME]`, `[EVENT_END_DATE_DATE]`, `[EVENT_END_DATE_TIME]` | Separate event dates and times. |
| `[SHORT_DESCRIPTION]`, `[DESCRIPTION]`, `[EVENT_LINK]` | Event content and public link. |
| `[LOCATION]`, `[LOCATION_NAME]`, `[LOCATION_ADDRESS]`, `[LOCATION_NAME_ADDRESS]` | Location details. |
| `[DOWNLOAD_CERTIFICATE_LINK]` | Inherited billing registration certificate link; do not treat it as a member-specific certificate link. |

`[REGISTRATION_DETAIL]` is the correct spelling; `[MEMBER_DETAIL]` is the useful choice for a personalised member summary. Use the detail tags in the body rather than a plain-text subject.

These instructions describe group member confirmations. Optional attendee collection in the shopping cart does not by itself guarantee a separate confirmation to every cart attendee. Test the actual checkout and email flow you use.

## Check the Result

Submit a test booking for each payment/registration type you offer. Check the billing email and administrator notification, then use different member names and email addresses to verify personalisation and delivery of group member confirmations.
