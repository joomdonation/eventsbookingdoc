---
title: 'Registration Threshold Notification'
published: true
---

Use **Events Booking - Registration Threshold Notification** to email your team when an event reaches selected numbers of booked places. For example, notify a training coordinator at 20 places so they can arrange a larger room, then again at 40 places so they can add staff.

Thresholds are numbers of places, such as `20,40`, rather than percentages of event capacity. Group bookings contribute their number of places. The count includes **Paid** registrations, **Pending** offline registrations, and the event's **Private Booking Count**; group member records are not added again as extra places. Pending online payments and waiting-list entries are excluded from this count.

## Configure the Plugin

1. Go to **System -> Plugins** and open **Events Booking - Registration Threshold Notification**.
2. Enter comma-separated **Notification Emails**, for example `training@example.com,operations@example.com`.
3. Enter the **Subject** and **Message**. Both are required for a notification to be sent.
4. Enter **Default Thresholds**, for example `20,40`. Use positive whole numbers separated by commas.
5. Set **Status** to **Enabled** and save.
6. Configure an event-specific threshold if needed, then test using a small disposable event.

| Setting | Purpose |
| --- | --- |
| **Notification Emails** | Recipients for threshold alerts. Enter addresses explicitly to use the same team for all events. |
| **Subject** | Email subject, with event and threshold tags if needed. |
| **Message** | Email body sent for each newly reached threshold. |
| **Default Thresholds** | Thresholds used when an event has no override. |

If **Notification Emails** is empty in the plugin, the plugin checks the event's **Notification Emails**, then Events Booking's global **Notification Emails**, and finally Joomla's **From Email**. Main-category recipient overrides are not part of this selection. Sender settings come from Events Booking's global email settings or Joomla's mail configuration.

## Override Thresholds for an Event

Edit the event under **Events Booking -> Events** and open its **Registration Threshold Notification** tab. Enter its **Registration Thresholds**, such as `10,25`, and save.

Leave this field empty to use the plugin's **Default Thresholds**. A nonempty event list replaces the default list for that event; it does not add to it. Clearing an event's field therefore restores the defaults rather than disabling its alerts.

For recurring events, each event has its own registration count and notification history. Check the threshold settings on the individual dates you intend to monitor.

## Write the Subject and Message

Use these tags alongside the [event information tags](/email-tags/common-tags#event-information-tags):

| Tag | Value |
| --- | --- |
| `[THRESHOLD]` | The threshold being reported by this email. |
| `[TOTAL_REGISTRANTS]` | The event's current booked-place count when the check runs. |
| `[EVENT_TITLE]` | Event title. |
| `[EVENT_DATE]` | Event start date in the configured format. |

For example, use this subject:

```text
[EVENT_TITLE] has reached [THRESHOLD] booked places
```

And this message:

```text
The event [EVENT_TITLE] on [EVENT_DATE] has reached the [THRESHOLD]-place milestone.
Current booked places: [TOTAL_REGISTRANTS]
Please review the room and staffing arrangements.
```

## When Notifications Are Sent

The plugin checks the count when an offline registration is stored and when a non-offline registration completes its payment-success workflow. It does not need a scheduled task. Enabling the plugin or saving new thresholds does not immediately scan existing events.

Each threshold is reported once per event. If a booking moves the count from 18 to 43 with thresholds `20,40`, two emails are sent: one for 20 and one for 40. Both show the current total of 43. An unsent threshold below an event's existing count can also be reported the next time an eligible registration/payment action runs.

If cancellations later reduce the count, a previously reported threshold is not reset. Changing the threshold list does not clear the event's recorded notification history. Treat these alerts as booking milestones rather than a repeating low/high-capacity monitor.

## Check the Result

Use a disposable event with thresholds `2,4` and explicit recipient addresses:

1. Complete an eligible registration and confirm that no threshold email is sent below two places.
2. Bring the count to two and check the subject, message, recipients, and replaced tag values.
3. Add a group that crosses the next threshold and check the resulting total.
4. Complete another booking above a previously reported threshold and confirm that the same milestone is not sent again.
5. If you use online payments, test the payment-success notification path as well as offline registration.

If an alert is missing, check the event's threshold override, recorded booking count, recipient settings, nonempty subject/body, and Joomla email delivery. An earlier notification for the same threshold also prevents another alert. **Log Emails** in Events Booking Configuration can help you investigate outgoing messages.
