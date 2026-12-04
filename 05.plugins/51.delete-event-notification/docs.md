---
title: 'Delete Event Notification'
published: true
---

Use **Events Booking - Delete Event Notification** to email administrators when an event is deleted through Events Booking. This can help a team keep track of events removed by different event managers.

The notification is sent during the deletion action, before the event record is removed. Unpublishing or cancelling an event does not trigger this plugin. For cancellation messages to attendees, see [Cancel Event](/basic-setup/events/cancel-event).

## Configure the Notification

1. Check that Joomla can send email and that the intended recipients are entered in **Events Booking -> Configuration -> Notification Emails**. Separate multiple addresses with commas.
2. Go to **System -> Plugins** and open **Events Booking - Delete Event Notification**.
3. Enter a **Subject**, for example `Event deleted: [EVENT_TITLE]`.
4. Enter a **Message** containing the event details your administrators need. Both **Subject** and **Message** must be filled in for a notification to be sent.
5. Set **Status** to **Enabled** and save.
6. Test with a disposable event before relying on the notification for your event-management workflow.

The plugin uses the global **Notification Emails** setting. Recipient overrides on an event or category do not change this notification's recipients. If the global setting is empty, it falls back to the sender email address selected from Events Booking's global email settings or Joomla's mail configuration. Enter recipients explicitly if deletion alerts should go to a particular team.

## Write the Message

Use [event information tags](/email-tags/common-tags#event-information-tags) such as `[EVENT_TITLE]`, `[EVENT_ID]`, `[EVENT_DATE]`, and `[LOCATION_NAME]` in the subject and body. For example:

```text
The following event was selected for deletion:

Event: [EVENT_TITLE]
ID: [EVENT_ID]
Date: [EVENT_DATE]
Location: [LOCATION_NAME]
```

The message is about the event being removed. Registration-specific tags, such as an attendee's name or payment amount, do not have a registration record to describe in this notification. An event link included in the message may no longer open after deletion.

## Deleting Several Events or a Recurring Series

The plugin sends a separate notification for each event in the deletion action. Deleting a recurring parent also includes its child events, so a series can produce several emails. Review who should receive these messages before deleting a large series.

## Check the Result

Create a disposable event with a recognizable title and date, delete it through Events Booking, and check the configured recipients' inboxes. Confirm that the subject and message show the expected event values.

If no email arrives, check that the plugin is enabled, both message fields are filled in, the global recipient addresses are correct, and Joomla email delivery works. Enable **Log Emails** in Events Booking Configuration if you need to investigate generated messages; see [Use Emails Log](/troubleshootings/use-email-logs).
