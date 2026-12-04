---
title: 'Notification Email doesn''t work'
---

If registration emails do not arrive, first separate a delivery problem from a message that was not due to be sent.

1. In **System -> Global Configuration -> Server -> Mail Settings**, send Joomla's test email. If it fails, correct Joomla's mail configuration with your hosting or mail provider before testing Events Booking.
2. Review **Send Notification Emails**, **From Name**, **From Email** and **Notification Emails** in [Configuration](/getting-started/configuration#email-settings). Also check event/main-category recipient overrides and the registrant's saved email address.
3. Confirm the action should send this message. A Pending online booking, an offline submission, a payment confirmation and an administrator approval are different triggers. Check the relevant [email guide](/email-tags) and that its subject/body are not empty.
4. Enable **Log Emails**, repeat the appropriate action and inspect **Tools -> Emails Log**. See [Use Email Logs](/troubleshootings/use-email-logs) to interpret the result.

A log entry shows that Events Booking reached the sending process; it does not prove delivery or acceptance by the recipient's server. Check any Joomla warning, spam folder and your mail provider's delivery logs. If only some recipients fail, compare their addresses and provider responses.

When contacting support, include the action, event/registration ID, expected recipient and any error text. Use a private support ticket for site-specific information.
