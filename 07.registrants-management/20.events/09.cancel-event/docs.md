---
title: 'Cancel Event'
published: true
routes:
    default: "/registrants-management/events/cancel-event"
    aliases:
        - "/basic-setup/events/cancel-event"
taxonomy:
    category: [docs]
---

Cancel an event when it will no longer take place and you need to stop registrations and notify affected attendees. This is different from unpublishing an event, which hides it without carrying out the event cancellation workflow, or allowing a registrant to cancel their own booking.

## Before Cancelling

Review the event and its registrants, and prepare any refund arrangements separately. Cancelling an event does not automatically refund payments.

1. Go to **Events Booking -> Setup -> Emails & Messages** and open **Registration Email Messages**.
2. Configure **Event Cancel Email Subject** and **Event Cancel Email Body**. Explain that the event is cancelled and what attendees should do next, including how you will handle payments where applicable.
3. Check your wording and email delivery with a test event before using this action for a live event.

## Cancel One Event

1. Go to **Events Booking -> Events -> Events**.
2. Select the checkbox for **one event**.
3. Open the toolbar actions menu and choose **Cancel Event**. Confirm the action when prompted.

Cancel one event at a time: the current administrator action processes only the first selected event. To cancel a recurring series, review and cancel each applicable occurrence separately, including any dates with bookings.

## What Happens

- The event is marked **Cancelled** and no longer accepts registrations.
- Paid registrations and registrations using offline payment methods are changed to **Cancelled**.
- Cancellation emails are sent to Paid registrants and Pending offline-payment registrants. The action does not notify every registration status; for example, waiting-list registrations and Pending online-payment registrations are not included in that email selection.

Do not assume that every registration record has been changed or every interested person has been notified. Review the remaining statuses and arrange any additional communication your event requires.

## Check the Result

1. Confirm the event is **Cancelled** in Events management and registration is unavailable on the frontend.
2. Review its registrant list and remaining statuses.
3. Confirm delivery of the cancellation email to a test recipient, then follow up on any required communication and refunds separately.

Republishing an event does not by itself restore cancelled registrations or undo cancellation emails. Review the records and your communication plan before reopening bookings.
