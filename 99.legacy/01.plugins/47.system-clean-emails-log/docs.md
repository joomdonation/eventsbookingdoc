---
title: 'System - Clean Emails Log'
published: false
media_order: system-clean-email-logs.png
routes:
    default: "/plugins/system-clean-emails-log"
visible: false
searchable: false
taxonomy: {}
---

>>> **Legacy plugin.** This system plugin was removed in Events Booking 5.0.7. Do not use these historical instructions to set up a current site.

## Current Replacement

Use the **[Events Booking - Clean Emails Log](/scheduled-tasks/clean-emails-log)** scheduled task:

1. Go to **System -> Plugins** and enable **Task - Events Booking**.
2. Go to **System -> Scheduled Tasks**, create a task of type **Events Booking - Clean Emails Log**, and set its parameters.

## Historical Instructions (Before Version 5.0.7)

The information below describes the removed plugin. Keep it only as a reference when reviewing or migrating an old installation.

When enabled, this plugin deletes email log entries older than the configured number of days. The default is 90 days. This reduces the space the email log uses in the database.

### Configure The Plugin
To have system send registrants to administrators email, you need to go to **System -> Plugins**, find and enable **System - Events Booking Clean Email Logs** plugin. It has following parameters, you can review and change it to suit your needs if needed

- **Number Days**: Enter Number Of Days you want to keep your emails in emails log.  If emails older than this configured Number Days, it will be deleted automatically by the plugin.

![system-clean-email-logs](system-clean-email-logs.png "system-clean-email-logs")
