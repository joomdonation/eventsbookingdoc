---
title: 'Clean Emails Log'
published: true
media_order: task-eventsbooking-clean-email-logs.png
---

When **Log Emails** is enabled in Events Booking Configuration, the extension stores copies of its outgoing messages for investigation under **Tools -> Emails Log**. Use this task to delete old log entries while retaining a recent history.

This cleans the Events Booking database log. It does not delete registration records or messages already delivered to an email inbox. Export or save any historical messages you need before reducing retention.

## Create and configure the scheduled task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Clean Emails Log**.
3. Set the retention period, choose a schedule and save with the task enabled.

![Clean Emails Log task](task-eventsbooking-clean-email-logs.png)

## Task Basic Fields

For daily cleanup, choose **Execution Rule -> Interval, Days** and set **Interval in Days** to **1**. Choose the execution time offered by Joomla and ensure its scheduler runs automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

## Task Parameters

Set **Days to delete emails log after it is sent** to the history you want to retain. The task form defaults to **30** days and accepts positive whole days. For example, with **30**, each run removes entries whose sent date is at least 30 calendar days old.

The schedule and retention period are separate: running daily does not mean messages are deleted after one day. All qualifying entries are removed in a run; there is no batch-size setting.

## Check the Result

On a copy of the site with known older and newer log entries, run the task and reopen **Tools -> Emails Log**. Confirm that the older entries have been removed and recent entries remain. Check Joomla's task execution history if cleanup does not run.

See [Use Emails Log](/troubleshootings/use-email-logs) for investigating outgoing messages before they reach the retention limit.
