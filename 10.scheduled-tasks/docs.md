---
title: 'Scheduled Tasks'
media_order: eventsbooking-tools.png
published: true
---

Use Joomla's task scheduler to send event and payment reminders, email registrant lists, and clean up old registration data or generated files. Enable **Task - Events Booking** under **System -> Plugins** to make the current task types available.

Create only the tasks your site needs. Start with reminder/reporting tasks, then choose retention periods and test cleanup tasks before enabling them on live data. The older House Keeping plugin and removed system-plugin processes are historical implementations; the task pages below describe the current routines.

## Running and Checking Tasks

1. Go to **System -> Scheduled Tasks**, click **New**, and select the Events Booking task type described on its page.
2. Give the task a recognizable title and configure its task-specific parameters.
3. Choose the **Execution Rule** and interval under **Basic Fields**, then save with the task enabled.
4. Make sure Joomla's scheduler is configured to execute tasks automatically. Saving an enabled task alone does not establish that scheduled executions are occurring.
5. Test using disposable records or a copy of the site, inspect the execution result/history, and check the actual email, data or files affected.

The **schedule** controls when checks run. A task's **timing window or retention period** controls which records or files qualify. These are separate settings: running cleanup daily does not mean deleting everything older than one day unless that task uses a one-day threshold.

Allow enough runs for tasks that process batches. For reminders, also allow enough time inside any sending window. A successful scheduler result confirms that the routine finished; verify the expected result separately, including recipient delivery for email/SMS tasks.

Back up data/files before testing deletion tasks. Avoid duplicate old/new processes for the same reminder or cleanup job; follow each page's migration guidance where applicable.

## In This Chapter

- [Offline Payment Handle](/scheduled-tasks/offline-payment-handle) - Remind Pending offline bookings to pay and optionally cancel eligible unpaid bookings.
- [Deposit Payment Reminder](/scheduled-tasks/deposit-payment-reminder) - Remind the booking person about an outstanding balance before the event.
- [Email Registrants List](/scheduled-tasks/email-registrants-list) - Send one pre-event Excel snapshot per event to its configured recipients.
- [Delete Incomplete Payment Registrations](/scheduled-tasks/delete-incomplete-payment-registrations) - Permanently remove older abandoned online bookings and related registration data.
- [Incomplete Payment Registrations Notification](/scheduled-tasks/incomplete-payment-registrations-notification) - Alert administrators about recent Pending online booking attempts.
- [Clean Emails Log](/scheduled-tasks/clean-emails-log) - Retain a chosen number of days of outgoing-email logs.
- [Delete Old PDF Invoices](/scheduled-tasks/delete-old-pdf-invoices) - Remove generated invoice PDFs whose files are more than 24 hours old.
- [Delete Old PDF Tickets](/scheduled-tasks/delete-old-pdf-tickets) - Remove generated ticket PDFs whose files are more than 24 hours old.
- [Delete Old PDF Certificates](/scheduled-tasks/delete-old-pdf-certificates) - Remove generated certificate PDFs whose files are more than 24 hours old.
- [Delete Old QRCODEs](/scheduled-tasks/delete-old-qrcodes) - Remove older generated QR code image files.
- [Delete Past Events Index](/scheduled-tasks/delete-past-events-index) - Maintain Joomla Smart Search entries for events past the task's start-date cutoff.
- [Delete Orphan Files](/scheduled-tasks/delete-orphan-files) - Clean up eligible registration uploads after a configurable waiting period.
- [Send Reminder Emails](/scheduled-tasks/send-reminder-emails) - Send event reminders/follow-up emails, with optional certificate attachments.
- [Send SMS Reminders](/scheduled-tasks/send-sms-reminders) - Send event reminders/follow-up text messages through your SMS gateway.
