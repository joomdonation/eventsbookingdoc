---
title: 'Email Registrants List'
media_order: task-eventsbooking-email-registrants-list.png
published: true
---

Use this task to export an upcoming event's registrants to an Excel file and email it to the configured administrators before the event starts. It is useful for preparing attendee lists for a venue or event team.

The event must be published and still upcoming. The task processes one event per run and records that its list has been processed; it is a pre-event snapshot, not a regularly refreshed report for the same event.

## Create and Configure the Scheduled Task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Email Registrants List**.
3. Set the parameters below, choose a schedule, and save with the task enabled.

![Email Registrants List task](task-eventsbooking-email-registrants-list.png)

## Task Basic Fields

For several events close together, run the task every 10 or 20 minutes. For example, choose **Execution Rule -> Interval, Minutes** and set **Interval in Minutes** to **10**. Because only one event is processed per run, leave enough runs before the first event starts. See [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

## Task Parameters

| Setting | Meaning |
| --- | --- |
| **Number Of Days/Hours** | Size of the pre-event window. Default **1**. |
| **Days Or Hours** | Choose **Days** or **Hours**; default **Days**. |

For example, **2** with **Days** includes upcoming events within two calendar days of starting. **2** with **Hours** uses an hour-based window. The task runs on its schedule, so allow enough time to process all due events rather than expecting delivery at an exact timestamp.

## Recipients and Export Content

The event's **Notification Emails** is used when filled in; otherwise the global Events Booking notification recipients are used. The event creator also receives the list when **Send Notification Email To Event Creator** is enabled. Configure the recipients deliberately because the attachment contains registration data.

The file uses the extension's registrant export settings and fields. Review [Export Registrants](/registrants-management/export-registrants) and test its contents before sharing it with your event team.

## Setup Email Subject and Email Body

Under **Events Booking -> Emails & Messages**, find **Send Registrants List Email Subject** and **Send Registrants List Email Body**. Their keys are `send_registrants_list_email_subject` and `send_registrants_list_email_body`.

Use [event information tags](/email-tags/common-tags#event-information-tags) to describe the event. Registration-specific attendee tags do not describe a single recipient here; the attendees are in the attached list.

## Check the Result

Create a published test event with a few registrations, put its start date inside the configured window, and run the task. Check the recipient addresses, attachment columns/records and replaced event tags. Run again to confirm that the same event is not processed as a recurring report.

Use the event's [Send Registrants](/basic-setup/events/send-registrants) action when you need another snapshot on demand. If no attachment arrives, check that the event has registrations to export as well as working email delivery. A scheduler success does not by itself confirm that an attachment was generated and delivered.
