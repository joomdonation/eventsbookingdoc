---
title: 'Auto Event Data'
published: true
---

Use **Events Booking - Auto Event Data** to calculate event dates relative to the event's start date when you save it. For example, open registration 30 days before each workshop and close registration two hours before it starts.

The plugin fills selected date fields. It does not enable the related features: cancellation still needs to be allowed, and an early bird deadline still needs a discount configured on the event.

## Set Up Automatic Dates

1. Go to **System -> Plugins** and open **Events Booking - Auto Event Data**.
2. In **Categories**, select the categories that should use these rules, or leave it empty for all categories. Use **Exclude Categories** for exceptions. These selectors check the event's main category, not its additional categories or a parent category's descendants automatically. An exclusion takes priority.
3. Set **Only Set If Empty** to **Yes** if manually entered dates should be retained. The default is **No**, which recalculates enabled dates each time an applicable event is saved.
4. Set the required **Enable Auto ...** switches to **Yes**, then enter each field's offset and unit.
5. Set **Status** to **Enabled** and save the plugin.
6. Create or edit a test event in an applicable main category, set its start date and time, and save it. Reopen it to check the calculated dates.

Enabling the plugin does not immediately update all existing events. Its rules run when an event is saved through the event form; no scheduled task is required.

## Choose the Offset

Each enabled field has its own **Offset** and **Unit** settings. Choose **Days** or **Hours**.

| Offset | Result |
| --- | --- |
| Positive, such as **30** | That many days or hours before the event starts. |
| **0** | The same date and time as the event start. |
| Negative, such as **-2** | That many days or hours after the event starts. |

For example, for an event starting on **15 March at 10:00**, **Cut Off Date Offset** **2** with **Cut Off Date Unit** **Hours** gives **15 March at 08:00**. The same offset in **Days** gives **13 March at 10:00**. A value of **-2** with **Hours** gives **15 March at 12:00**.

For a typical workshop, enable **Enable Auto Registration Start Date**, set its offset to **30** and unit to **Days**, then enable **Enable Auto Cut Off Date**, set its offset to **2** and unit to **Hours**. Leave the other automatic date switches disabled until needed.

## Available Date Fields

| Enable switch | Date it calculates |
| --- | --- |
| **Enable Auto Registration Start Date** | When registration opens. |
| **Enable Auto Cut Off Date** | When registration closes. |
| **Enable Auto Cancel Before Date** | Deadline for registrants to cancel, when cancellation is allowed. |
| **Enable Auto Registrant Edit Close Date** | Deadline for editing registration information, when editing is allowed. |
| **Enable Auto Publish Up** | Start of the event's publication window. |
| **Enable Auto Publish Down** | End of the event's publication window. |
| **Enable Auto Early Bird Discount Date** | Deadline used by the event's early bird discount. |

All offsets use the event's start date, including **Publish Down**. They are not based on the event end date or the time you save the form. Date calculations use the Joomla site's time zone; check your intended dates and times after saving.

## Existing Dates and Recurring Events

With **Only Set If Empty** set to **Yes**, a previously calculated date is retained on later saves too. Changing the event start date therefore does not recalculate a nonempty deadline. Set this option according to whether you want to preserve existing values or keep dates aligned with the current start date.

When you save a recurring parent event that matches the category rules, the plugin also processes its child events. Each child's enabled dates are calculated from that child's own start date. This applies even when you are not using **Update Children Events** to copy other event settings; review existing child deadlines before enabling automatic overwrites.

## Check the Result

Test one event before applying the rules broadly:

1. Save it and reopen the form to check every enabled date.
2. Change its start date, save again, and confirm that **Only Set If Empty** gives the intended result.
3. Check an excluded main category and an event that only has an included category under **Additional Categories**.
4. For a recurring series, inspect several child dates.
5. Check the frontend publication and registration windows, and any cancellation or discount deadline you enabled.

See [Add New Event](/basic-setup/events/add-new-event) and [Recurring Events](/basic-setup/events/recurring-events) for the event settings these rules affect.
