---
title: 'Incomplete Payment Notification'
published: false
media_order: plugin_parameters.png
routes:
    default: "/plugins/incomplete-payment-notification"
visible: false
searchable: false
taxonomy: {}
---

>>> **Legacy plugin.** This system plugin was removed in Events Booking 5.0.7. Do not use these historical instructions to set up a current site.

## Current Replacement

Use the **[Events Booking - Incomplete Payment Registrations Notification](/scheduled-tasks/incomplete-payment-registrations-notification)** scheduled task:

1. Go to **System -> Plugins** and enable **Task - Events Booking**.
2. Go to **System -> Scheduled Tasks**, create a task of type **Events Booking - Incomplete Payment Registrations Notification**, and set its parameters.

## Historical Instructions (Before Version 5.0.7)

The information below describes the removed plugin. Keep it only as a reference when reviewing or migrating an old installation.

Each time the plugin runs, it will check and send notification to administrators list of registration records which failed to pay for the registration (payment processing error or users ignore the payment process....). By default, it will be run every 12 hours, you can change **Cache Time (Hours)** parameter to run it more often (for example, every 4 hours)

### Configure The Plugin
Go to **System -> Plugins** and enable **System - Incomplete Payment Registrations Notification**. Adjust the following settings as needed.

- **Notification Emails**: Enter emails you want to receive a notification, comma separated. For example email1@domain.com,email2@domain.com. If you leave it empty, the **Notification Emails**  in event or in Events Booking -> Configuration will receive notifications.
- **Subject**: Subject of the notification email.
- **Message**: Message of the notification email.

### Supported Tags
- Use [IDS] tag to show IDs of the registration records which did not complete payment (comma separated)
- Use [LINKS] tag to show IDs of these registration records and link to each registration record (from backend registrants management)


![plugin_parameters](plugin_parameters.png "plugin_parameters")
