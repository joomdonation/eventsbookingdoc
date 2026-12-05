---
title: 'Emails & Messages'

media_order: emails-messages.png
routes:
    default: "/emails-messages/configuration"
    aliases:
        - "/basic-setup/emails-messages"
taxonomy:
    category: [docs]
---

Events Booking stores editable messages for registration forms, completion pages, and emails. Review them before accepting registrations so they describe your payment instructions, contact details, and event arrangements correctly. These messages are separate from the interface wording edited under [Translation](/features/language-wording/translation).

## Find and Edit a Message

1. Go to **Events Booking -> Setup -> Emails & Messages**.
2. Search by message key, English title, or words in the saved message. Use the group filter to narrow the list.
3. Open the message, edit its text, and click **Save** or **Save & Close**.
4. Repeat for the corresponding subject or body where these are separate items.

![Emails & Messages](emails-messages.png)

Use the **Available Tags** shown beside the editor to insert supported placeholders. Keep their square brackets and spelling intact. For example, `[EVENT_TITLE]` inserts the event title and `[REGISTRATION_DETAIL]` inserts registration details where supported. See [Email Tags](/email-tags) for message-specific guidance.

**Events Booking -> Tools -> Legacy Emails & Messages** opens the older interface, which groups messages on tabs. Instructions referring to those tabs can also be followed by searching for the message in the current interface.

## Who Receives Registration Emails

Joomla's mail configuration must work first. Then check **Mail Settings** on the **General** tab of **Events Booking -> Configuration**. See [Configuration](/getting-started/configuration) for recommended starting values.

### Choose the Recipients

**Send Notification Emails** controls the emails sent for a new registration:

| Option | Registrant (and group members) | Administrators |
| --- | --- | --- |
| **Enable** | Yes | Yes |
| **Only To Admin** | No | Yes |
| **Only To Registrants** | Yes | No |
| **Disable** | No | No |

An event can override this on its **Options** tab. Leave **Use Global** selected to follow Configuration.

- **Registrant:** the confirmation goes to the email address entered on the registration form. It also goes to the address entered in any custom field that has **Receive Confirmation Email** set to **Yes**.
- **Group members:** each member also receives an email when **Send Confirmation Email To All Group Members** is set to **Yes**. You need to collect an email address for each member, and the **Group Member Email Subject** and **Group Member Email Body** must not be empty.
- **Administrators:** Events Booking uses the event's **Notification Emails** (on its **Advanced Settings** tab), then the main category's **Notification Emails**, then the global **Notification Emails**. Only the first one filled in is used; the lists are not combined. If all are empty, the notification goes to the sender address.
- **Event creator:** when **Send Notification Email To Event Creator** is set to **Yes**, the user who created the event also receives the notification.

For example, enter **events@example.com** globally and **training@example.com** in your training category. Registrations for training events then notify the training address instead of the global one. If both should receive them, enter both in the category, separated by a comma.

### Set the Sender and Reply Address

| Setting | How it is used |
| --- | --- |
| **From Name** / **From Email** | An event's own values (on its **Advanced Settings** tab) come first, then the global values, then the sender in Joomla's Global Configuration. At each level, enter both a name and a valid email address; otherwise the pair is skipped. |
| **Reply To Email** | Where replies from registrants should go. An event's value takes precedence over the global one. For registration emails, if the event has none and **Send Notification Email To Event Creator** is **Yes**, replies go to the event creator instead of the global address. |

Replying to the administrator notification for a new registration can reach the registrant, because their address is added as a reply address.

### Other Mail Options

- **Send Attachments To Admin:** attaches files uploaded on the registration form to the administrator notification.
- **Use Joomla Mail Template:** wraps emails in Joomla's mail template layout instead of the Events Booking layout. It requires Joomla 5.2 or later, and the setting is shown only when the HTML mail template layout is enabled in the options of Joomla's Mail Templates.

## Review the Main Registration Messages

| Message | Purpose |
| --- | --- |
| Registration Form Message (Individual) / Registration Form Message (Group) | Introduce the registration form. |
| Number Of Members Form Message / Member Information Form Message | Explain the group size and attendee information steps. |
| Thank You Message / Thank You Message (Offline) | Explain what happens after registration, including offline payment instructions. |
| Cancel Message | Explain what happens when a customer returns after cancelling payment. This is different from cancelling an existing registration. |
| Admin Email Subject / Admin Email Body | Notify administrators about a registration. |
| User Email Subject / User Email Body | Confirm the booking to the person who registers. |
| User Email Body (Offline Payment) | Give bank transfer, cash, or other offline payment instructions. |
| Group Member Email Subject / Group Member Email Body | Confirm attendance to individual group members when **Send Confirmation Email To All Group Members** is enabled. Use `[MEMBER_DETAIL]` for member details where supported. |
| Registration Approved Email Subject / Registration Approved Email Body | Notify a registrant when a pending registration is approved. |

For an offline booking, explain how to pay, what reference to use, and when the administrator will approve it. A completion page alone does not mean that online payment has been confirmed; email timing also depends on the payment method and Configuration settings.

## Shared Messages and Event Overrides

For messages available at all three levels, Events Booking uses the first nonempty value in this order:

1. The event's **Messages** tab.
2. The main category's **Messages** tab.
3. The global **Emails & Messages** value.

Leave event/category overrides empty when you want the shared message. Not every message has an event or category override. Shopping cart checkout has dedicated messages for the multi-event booking; review those when **Activate Shopping Cart** is enabled rather than relying on a single-event message.

On multilingual sites, editable translations appear for supported messages in the **Translation** tab. Check both the global message and any event/category override in the language used by the registrant.

## Messages for Other Workflows

Review the relevant messages when enabling these features:

- [Registration cancellation](/features/registration-options/customer-cancellation): cancellation confirmation and administrator notifications.
- [Waiting lists](/features/registration-options/waiting-list): form and completion messages, confirmation to the applicant, notification to administrators, and the invitation to take an available place. The latter is separate from the initial waiting list confirmation.
- [Email reminders](/emails-messages/email-reminders): a separate subject and body for each reminder.
- [Deposit payments](/payments-pricing/deposit-payment): remaining payment messages and deposit payment reminders.
- Invitations: **Invitation Form Message**, **Invitation Complete Message**, **Invitation Email Subject**, and **Invitation Email Body**.

Editing text does not enable its associated feature or schedule delivery. Configure the workflow using its setup guide. Use [Conditional Text](/emails-messages/conditional-text) when instructions should appear only for a particular payment method or registration value.

## Check the Result

1. In Joomla's **System -> Global Configuration -> Server** tab, use **Send Test Mail** to confirm your site can send email.
2. In **Events Booking -> Configuration -> General -> Mail Settings**, set **Log Emails** to **Yes**.
3. Complete a test registration, using an email address you can check. Test free, online, offline, group, and cart bookings where your site offers them. For online payments, complete the payment.
4. Inspect the completion page and the emails received by the registrant and administrator. Check placeholder replacement, links, recipient addresses, and translated content.
5. Open **Events Booking -> Tools -> Emails Log** to see the recorded emails. You can filter by recipient (**Admin** or **Registrants**) and email type, and open an entry to read its content.

### Troubleshooting

| Problem | What to check |
| --- | --- |
| An old message still appears | Check the event and main category overrides, and the translation for the registrant's language. |
| No email appears in the log | Check **Log Emails**, **Send Notification Emails** (including the event's override), the recipient addresses, and that the message subject and body are not empty. For online payments, confirm that the payment was completed. |
| The email is logged but not received | A log entry does not prove delivery. Check the spam folder, run Joomla's test mail again, try clearing custom **From Name** and **From Email** values, and ask your hosting provider to check the mail server. |
| The wrong administrator receives notifications | Check **Notification Emails** on the event, then its main category, then Configuration, and **Send Notification Email To Event Creator**. |

See [Notification Email Doesn't Work](/troubleshootings/notification-email-doesnt-work) for more help. The log stores a copy of each email, so see [Clean Emails Log](/scheduled-tasks/clean-emails-log) if you want old entries removed automatically.
