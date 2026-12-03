---
title: 'Emails & Messages'
taxonomy:
    category:
        - docs
media_order: emails-messages.png
---

Events Booking stores editable messages for registration forms, completion pages, and emails. Review them before accepting registrations so they describe your payment instructions, contact details, and event arrangements correctly. These messages are separate from the interface wording edited under [Translation](/basic-setup/Translation).

## Find and Edit a Message

1. Go to **Components -> Events Booking -> Emails & Messages**, or **Setup -> Emails & Messages** within Events Booking.
2. Search by message key, English title, or words in the saved message. Use the group filter to narrow the list.
3. Open the message, edit its text, and click **Save** or **Save & Close**.
4. Repeat for the corresponding subject or body where these are separate items.

![Emails & Messages](emails-messages.png)

Use the **Available Tags** shown beside the editor to insert supported placeholders. Keep their square brackets and spelling intact. For example, `[EVENT_TITLE]` inserts the event title and `[REGISTRATION_DETAIL]` inserts registration details where supported. See [Email Tags](/email-tags) for message-specific guidance.

**Tools -> Legacy Emails & Messages** opens the older interface, which groups messages on tabs. Instructions referring to those tabs can also be followed by searching for the message in the current interface.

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

- [Registration cancellation](/basic-setup/enable-cancel-registration): cancellation confirmation and administrator notifications.
- [Waiting lists](/basic-setup/waiting-list): form and completion messages, confirmation to the applicant, notification to administrators, and the invitation to take an available place. The latter is separate from the initial waiting list confirmation.
- [Email reminders](/basic-setup/auto-reminder): a separate subject and body for each reminder.
- [Deposit payments](/basic-setup/deposit-payment): remaining payment messages and deposit payment reminders.
- Invitations: **Invitation Form Message**, **Invitation Complete Message**, **Invitation Email Subject**, and **Invitation Email Body**.

Editing text does not enable its associated feature or schedule delivery. Configure the workflow using its setup guide. Use [Conditional Text](/basic-setup/conditional-text) when instructions should appear only for a particular payment method or registration value.

## Check the Result

Complete a test registration and inspect the actual completion page and delivered emails. Test free, online, offline, group, and cart bookings where your site offers them. Check placeholder replacement, links, recipient addresses, and translated content.

If an old message still appears, check the event and main category overrides. If email is missing, check the relevant notification settings and Joomla mail configuration. In **Configuration**, use **Log Emails Types** to select the email types to record, then inspect **Tools -> Emails Logs**. An email log helps inspect generated content; verify receipt in the destination mailbox too.
