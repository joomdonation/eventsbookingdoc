---
title: 'Disable Certain Email'
published: true
---

First identify the message and the action that sends it. Registration confirmations, reminders, plugin notifications and manually sent certificates use different controls.

- For registration notifications, review **Send Notification Emails** in [Configuration](/getting-started/configuration#email-settings).
- For reminders or optional plugin notifications, use the feature's sending/schedule settings when you want to stop that process.
- For messages using the standard sender, a blank effective subject or body suppresses that message. Edit it under **Events Booking -> Emails & Messages**, but check event, main-category and translated overrides which may supply another value.

Clearing a subject is not a universal off switch. Actions such as manually sending certificates or requesting a waiting-list payment require their message templates to be configured. Stop the corresponding action or sending process rather than leaving a required template incomplete.

Use the relevant [Email Tags guide](/email-tags) to identify the subject/body keys and trigger. Test the intended action after changing a setting, and confirm that messages you still need continue to arrive.
