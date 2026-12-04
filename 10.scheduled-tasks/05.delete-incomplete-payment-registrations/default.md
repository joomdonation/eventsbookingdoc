---
title: 'Delete Incomplete Payment Registrations'
media_order: task-eventsbooking-delete-incomplete-payment-registrations.png
published: true
---

Use this task to delete old **Pending** registrations that used an online payment method and never completed payment. Keep a suitable delay so that you can investigate payment problems and customers have time to finish paying before their records are removed.

It excludes offline payment registrations, Paid registrations, waiting-list entries and cancelled registrations. This is permanent data cleanup: back up the database and review outstanding payments before enabling it.

## Create and configure the scheduled task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Delete Incomplete Payment Registrations**.
3. Set the retention delay, choose a schedule, and save with the task enabled.

![Delete incomplete payment registrations task](task-eventsbooking-delete-incomplete-payment-registrations.png)

## Task Basic Fields

For a check every three days, choose **Execution Rule -> Interval, Days** and set **Interval in Days** to **3**. Choose the execution time offered by Joomla and ensure its scheduler runs automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

The execution interval controls how often cleanup runs. The retention delay below controls which records qualify. For example, a record reaches a ten-day delay and is deleted on the next scheduled run, rather than necessarily at the exact moment it becomes ten days old.

## Task Parameters

**Days to delete incomplete payment registrations after** defaults to **10**. The form accepts at least **5** days. The task compares calendar dates against the registration date, rather than an exact number of elapsed hours.

Each run deletes all qualifying billing/individual records and their group member records, saved custom-field answers and ticket-type selections. There is no batch-size setting. Uploaded files are handled separately by [Delete Orphan Files](/scheduled-tasks/delete-orphan-files).

Use [Incomplete Payment Registrations Notification](/scheduled-tasks/incomplete-payment-registrations-notification) if your team should first be alerted about recent unpaid online bookings. A Pending status can also indicate a payment-notification problem, so check the payment provider when a customer reports having paid.

## Check the Result

Test on a copy of the site with disposable records on both sides of the delay. Confirm that only eligible Pending online bookings and their related data are removed, while Paid and offline records remain. Review the scheduler result and the Registrants list after the run. Do not shorten retention on a live site merely to create test candidates.
