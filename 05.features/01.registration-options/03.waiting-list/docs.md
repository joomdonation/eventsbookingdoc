---
published: true
media_order: event-enable-waiting-list.png
title: "Waiting List"
routes:
    default: "/features/registration-options/waiting-list"
    aliases:
        - "/basic-setup/waiting-list"
taxonomy:
    category: [docs]
---

A waiting list lets visitors express interest when an event reaches capacity. Events Booking saves their details with **Waiting List** status and does not collect payment at that stage. Joining the list does not confirm a place.

## Enable the Waiting List

1. Go to **Events Booking -> Configuration** and set **Activate Waiting List Feature** to **Yes**.
2. Edit the event and set a positive **Capacity**. A capacity of 0 means unlimited places.
3. On **Options**, choose **Enable Waiting List**:
   - **Use Global** follows **Activate Waiting List Feature**.
   - **Yes** enables it for this event.
   - **No** disables it for this event.
4. Review **Waiting List Capacity** if you want to limit the number of people on the list; **0** means unlimited. Then save.

![Event waiting list setting](event-enable-waiting-list.png)

Review **Waiting List Form Message**, **Waiting List Complete Message**, the applicant's confirmation email, and the administrator notification under **Events Booking -> Setup -> Emails & Messages**. These are separate from the email offering a place after cancellation.

Waiting list registration uses the event's individual/group forms rather than adding a waiting booking to the cart. With shopping cart mode enabled, the group waiting list button is not offered. The individual waiting list button still depends on the event's **Registration Type** allowing individual registration. A disabled-registration event offers neither button. Check the full-event buttons when using cart mode.

## Offer Places When They Become Available

Choose how you want to manage released places.

### Notify Waiting List Applicants

Configure **Registrant Waiting List Notification Email Subject** and **Registrant Waiting List Notification Email Body** under **Events Booking -> Setup -> Emails & Messages**. When a registration is cancelled, Events Booking can email waiting list applicants so they can act on the available place. See [Notify Waiting List Email](/email-tags/notify-waiting-list) for the supported link and tags.

If you rely on these notifications, keep **Activate Waiting List Feature** set to **Yes** in Configuration, even for events that enable their own list: cancellations made by an administrator check this global setting. Applicants who already hold a registration for the event are skipped.

This notification is not an exclusive reservation for one person. Do not promise a place to everyone receiving it. To disable it, clear the subject, including applicable translated subjects.

### Request Payment from a Selected Applicant

Go to **Events Booking -> Registrants -> Registrants**, filter by **Waiting List**, select the booking, and use **Request Payment**. First review **Payment Request Email Subject** and **Request Payment Email Body** in **Events Booking -> Setup -> Emails & Messages**. Check the available capacity and group size before sending a request.

Alternatively, arrange payment directly, then change the booking from **Waiting List** to **Paid** after accepting it. Review the resulting emails and associated group records.

### Promote Applicants Automatically

Enable **Events Booking - Move Registrants** in **System -> Plugins** if you want cancellations to trigger automatic promotion. Check the event's **Move Registrants Settings** and the plugin's **Move Registrant Status**:

- **Paid** promotes the booking to an approved registration without collecting payment. This is suitable for free events or a process where payment is handled separately.
- **Pending** promotes it using **Offline Payment**, so payment can be collected manually.

The plugin selects the earliest waiting booking that fits the remaining capacity. A group too large for the available places can be skipped in favor of a smaller booking. **Allow Moving After Event Started** controls whether promotion can continue after the start; it defaults to **Yes**.

Automatic promotion does not charge a card. Decide how to collect payment before enabling it for paid events.

## Check the Setup

Fill a small test event, join its waiting list, and verify that the new record is **Waiting List** with no payment collected. Cancel a confirmed booking and test the notification or promotion method you chose. Check group sizes, email links, and payment handling. If no waiting list button appears, check the event capacity, current registrations, **Enable Waiting List**, and whether registration is still open.
