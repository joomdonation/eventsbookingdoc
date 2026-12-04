---
title: 'Delete Past Events Index'
published: true
media_order: delete-past-events-index.png
---

**Events Booking - Delete Past Events Index** is intended to remove past event entries from Joomla Smart Search. Its selection cutoff is an event **start date more than 24 hours ago**, rather than its end date. Review this timing for multi-day events and verify the search results on a test copy before enabling it.

This is search-index maintenance; it does not delete event or registration records. Use it only on a site where Events Booking events are indexed by Joomla Smart Search.

## Create and configure the scheduled task

1. Go to **System -> Plugins** and make sure the **Task - Events Booking** plugin is enabled.
2. Go to **System -> Scheduled Tasks**, click **New** in the toolbar to create a new scheduled task for **Events Booking - Delete Past Events Index** task type.
3. Choose a schedule and save with the task enabled. This routine has no additional task-specific parameters.

![delete-past-events-index](delete-past-events-index.png "delete-past-events-index")

## Task Basic Fields
Running the task every 12 or 24 hours is enough. Use the following values under **Basic Fields**.

- **Execution Rule**: Set to **Interval, Hours**
- **Interval in Hours**: Set to the number you want, for example, if you set it to 12, the task will be run every 12 hours.

## Check the Result

Test on a copy of the site containing identifiable older and upcoming indexed events. Run the task, inspect Joomla Smart Search entries and frontend search results, and confirm that the intended past entries are removed while upcoming event results remain. Ensure Joomla's scheduler runs automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).
