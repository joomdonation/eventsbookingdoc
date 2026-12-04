---
title: 'Delete Old PDF Certificates'
published: true
media_order: task-eventsbooking-delete-pdf-certificates.png
---

Use this task to free storage by removing generated certificate PDFs from the server once the files are more than 24 hours old. Keep separate copies of any generated documents or images you need to retain.

## Create and configure the scheduled task

1. Enable **Task - Events Booking** under **System -> Plugins**.
2. Go to **System -> Scheduled Tasks**, click **New**, and choose **Events Booking - Delete PDF Certificates**.
3. Choose a schedule and save with the task enabled. This task has no configurable file-retention parameter.

![Events Booking - Delete PDF Certificates task](task-eventsbooking-delete-pdf-certificates.png)

## Task Basic Fields

For daily cleanup, choose **Execution Rule -> Interval, Days** and set **Interval in Days** to **1**. A longer interval, such as seven days, leaves eligible files until the next run. Choose the execution time offered by Joomla and ensure the scheduler executes automatically; see [Running and Checking Tasks](/scheduled-tasks#running-and-checking-tasks).

Changing the schedule changes how often cleanup runs. It does not change the fixed 24-hour age threshold.

## Files Affected

- **Folder:** `media/com_eventbooking/certificates`, relative to the Joomla root.
- **File types:** PDF.
- **Age:** more than 24 hours since the file's last modification, rather than the event date or registration date.
- **Scope:** matching files directly in this folder; subfolders are not scanned.

Removing generated certificate files does not delete the corresponding registration records. The task removes all matching old files in a run; there is no batch-size setting. Recent matching files and unrelated file types remain.

## Check the Result

Test on a copy of the site with known older and recent generated files. Run the task, check its execution result, and confirm that eligible files have been removed while recent files remain. Check the associated registration records too.

The manual document-cleanup tools described under [Tools](/tools) have a different scope and can remove files without this age filter. Choose the operation according to what you want to retain.
