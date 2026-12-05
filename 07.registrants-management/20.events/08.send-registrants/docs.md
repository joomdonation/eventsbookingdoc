---
published: true
title: "Email a Registrant List"
routes:
    default: "/registrants-management/events/send-registrants"
    aliases:
        - "/basic-setup/events/send-registrants"
taxonomy:
    category: [docs]
---

Use **Send Registrants** to email an event's registrant list as a spreadsheet to administrators. For example, send the latest list to your events team before preparing attendance materials. This sends the list to the configured recipients; it does not email every registrant.

## Prepare the Message and Recipients

1. Go to **Events Booking -> Setup -> Emails & Messages** and open **Registration Email Messages**.
2. Configure **Send Registrants List Email Subject** and **Send Registrants List Email Body**. For example, use **Registrant list: [EVENT_TITLE]** as the subject.
3. Review **Notification Emails** on the event. If it is empty, this action uses **Notification Emails** from Configuration. Enter the intended addresses explicitly before sending.
4. If the event creator should also receive the file, set **Send Notification Email To Event Creator** to **Yes** in Configuration and check the event's **Created By** user.

Use [Event Information Tags](/email-tags/common-tags#event-information-tags) to include event details. **[TOTAL_REGISTRANTS]** inserts the event's total registrant count; review the exported rows separately if you need a list restricted to particular registration statuses.

## Send the List

1. Go to **Events Booking -> Events -> Events**.
2. Select the checkboxes for the events whose lists you want to send.
3. Open the toolbar actions menu and choose **Send Registrants**.

Events Booking generates a separate spreadsheet for each selected event and emails it to the recipients. No list is sent for an event with no registrant records to export. The file follows the configured registrant export settings; review the included fields before sharing attendee information with your team.

## Check Delivery

Test with one event and an administrator address you can check. Confirm that the message arrives with the correct event details, that the attachment opens, and that it contains the expected records and columns. Check the status column before treating every exported record as a confirmed attendee.

If delivery fails, review the recipients and Joomla mail configuration. See [Notification Email Doesn't Work](/troubleshootings/notification-email-doesnt-work) for troubleshooting.
