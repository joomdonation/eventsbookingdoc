---
title: 'Delete Orphan Files'
published: true
media_order: delete_orphan_files.png
---

Use this task to clean up uploads from **File** registration fields after an abandoned registration. It checks files in `media/com_eventbooking/files` and applies a waiting period before removing files that are not retained by its registration checks.

Pending online registrations do not retain their uploads indefinitely: their files can become eligible after the waiting period. Choose a delay that allows customers to complete payment and gives your team time to resolve delayed payment notifications. Back up uploads you need to retain before enabling cleanup.

## Create and configure the scheduled task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Delete Orphan Files**.
3. Set the waiting period, choose a schedule and save with the task enabled.

## Task Basic Fields

For a daily check, choose **Execution Rule -> Interval, Days** and set **Interval in Days** to **1**. Choose the execution time offered by Joomla and ensure its scheduler runs automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

## Task Parameters

**Hours to delete orphan files after** defaults to **72** hours, or three days. The form accepts positive whole hours. Keep a suitable margin for checkout and payment-notification delays rather than setting a very short period simply to save space.

The age is measured from each file's last modification. The task scans files directly in the standard upload folder, skips its protection/index files, and removes eligible uploads only after the waiting period. It does not delete registration records. All eligible files are processed in a run; there is no batch-size setting.

The manual [Remove orphan files](/tools#remove-orphan-files) tool has no waiting period. Use the scheduled task when you need age-based cleanup.

## Check the Result

Test on a copy of the site with disposable uploads: an abandoned older upload, a recent upload, and a file attached to a Paid or offline registration. Run the task and check that the intended older unused file is removed while retained and recent files remain. Include an unfinished online payment in your review when choosing the waiting period.
