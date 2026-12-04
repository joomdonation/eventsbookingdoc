---
title: 'Custom Field Quantity'
taxonomy:
    category:
        - docs
---

Use **Quantity Field** to limit how many saved registrations for an event can select an option in a **Radio**, **Checkboxes**, or single-select **List** field. For example, limit the number of attendees choosing each workshop session. If registrants may choose several options, use **Checkboxes**: selections in a multiple-select List are not counted correctly against the limits.

This is different from a **Number** input: registrants choose an option, while Events Booking tracks its availability. It also differs from the event's overall capacity. You can combine an option limit with a [fee](/basic-setup/custom-fields/custom-fee-fields), but the quantity limit does not itself add a charge.

## Configure Option Limits

For two workshop sessions with eight places each:

1. Go to **Events Booking -> Setup -> Custom Fields** and click **New**.
2. Set **Name** to **workshop_session**, **Title** to **Workshop Session**, and **Field Type** to **Radio**.
3. Enter **Morning Session** and **Afternoon Session** on separate lines in **Values**.
4. Set **Quantity Field** to **Yes**.
5. Enter **8** and **8** on separate lines in **Quantity Values**.
6. Assign the field to the event and choose the appropriate **Display In** value. For an attendee choice, use **Both Group Member Form And Individual Registration Form**.
7. Set **Required** to **Yes** if every attendee must choose a session, publish the field, and save.

Each quantity corresponds to the option on the same line in **Values**. Enter a positive limit for each option you want to restrict. A zero or missing quantity does not mean the option is sold out; it is not treated as a positive limit.

The existing screenshot illustrates the same setup using **Gender**, with **Males** and **Females** limited to eight selections each.

![Sample Custom Quantity Field](quantity_field.png)

## How Availability Is Counted

- Limits are counted separately for each event, even when the same field is assigned to several events.
- Confirmed registrations and pending registrations using an offline payment method count toward availability. Pending online payments, cancelled registrations, and waiting-list entries do not count in this calculation.
- The calculation counts saved field selections. An answer entered once on a group billing record is not automatically multiplied by the number of group members. Collect a separate answer on each group member form when each attendee uses one place.
- For multiple-choice fields, each selected option counts against its own limit.

Once an option reaches its limit, it is no longer offered on newly opened forms. When no option is left in a Radio or List field, the form shows a warning that there is no available option; reaching these limits does not close registration for the event. To stop bookings at a total number of places, also set the event capacity.

To show registrants how many places remain beside each option, set **Show Available Number For Each Quantity Option** to **Yes** in Configuration.

Keep the option text stable after registrations are collected, since availability is matched against saved answers. Do not use this as a substitute for event capacity or assume it manages a shared stock pool across different events.

## Check Availability

1. On a test event, use a small limit such as **1** for each option.
2. Open the form as an ordinary visitor. Users with registrants-management permission bypass option filtering, so an administrator's view is not a reliable availability test.
3. Complete a registration that counts toward availability, then reopen the form in a fresh visit and confirm the chosen option is no longer offered.
4. Cancel the test registration and check that the option becomes available again.
5. For group registration, test two members choosing the same option and review the saved member answers. Check the complete group workflow before relying on a limit for attendee places.
6. Check the result when all options are full.

The standard shopping cart checkout does not supply the per-event context used to filter these options. Use the individual/group registration workflow for event-specific quantity choices and test your setup before accepting bookings.
