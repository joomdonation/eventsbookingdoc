---
title: 'Add Edit Registrants'
media_order: 'add-edit-registrant.png'
visible: true
routes:
    default: "/registrants-management/add-edit-registrants"
taxonomy:
    category: [docs]
---

## Add a New Registration
Add a registration manually, for example when someone registers by phone.

1. Open the Registrants Management screen.
2. Select the event in the event filter. This is required before you can add a record.
3. Click **New** in the toolbar, enter the registration details, and save.

While filling in the form:

- If you select an existing **User**, Events Booking fills in the form fields automatically from the data stored for that user.
- The number of registrants is 1 by default. Enter a larger number to create a group registration. If your site collects group member information, save the record first, then fill in the member details.
- If the event has ticket types, select the quantity of each ticket type.
- Leave **Amount** empty to let Events Booking calculate the fees. If you enter the amounts yourself, check **Gross Amount** as well.
- A **Pending** registration is always saved with the offline payment method.

### Emails Sent When You Add a Record
For an individual registration, Events Booking sends the registration emails when you save the record, according to your **Send Notification Emails** setting. A record with the **Waiting List** status receives the waiting list email instead.

No email is sent when you create a group registration with more than one registrant (and no ticket types). After you enter the member details, use [Resend Email](/registrants-management/resend-emails) if you want to send the confirmation.

![add-edit-registrant](add-edit-registrant.png "add-edit-registrant")

## Edit a Registration
Click a record on the Registrants Management screen, or select its checkbox and click **Edit** in the toolbar. Update the details and save.

If your change affects the registration fee (for example, you change the value of a fee field or remove a group member), check **Re-Calculate Registration Fee** before saving. Otherwise the existing amounts are kept.

### Manage Group Members
These options are available on a group billing record when your site collects group member information.

- Click **Add New Member** to add a member. You can add up to 4 new members at a time. Save the record before adding more.
- Click **Remove** next to a member to remove that member from the group. An existing member is removed as soon as you confirm.

To allow editing the number of registrants of an existing group registration, set **Allow Changing Number Registrants** to **Yes** in Configuration.

### Change the Registration Status
Changing the status can send emails:

- From **Pending** or **Waiting List** to **Paid**: the registrant receives the [Registration Approved Email](/email-tags/registration-approved-email).
- To **Cancelled**: the registrant receives the cancellation email. See [Cancel Registrations](/registrants-management/cancel-registrations).

When you cancel a group billing record, its members are cancelled too. For a group which uses the offline payment method, any new status is also applied to the members.

### Move a Registrant to Another Event
Change the **Event** field and save. Check **Re-Calculate Registration Fee** if the new event has a different price. Reminder emails and SMS reminders are reset, so they can be sent again for the new event. If you move a single group member, that record leaves the original group.

## Publish, Unpublish, and Delete
Select the records and use the toolbar buttons.

- **Publish** marks the registrations as **Paid**. Pending and waiting list registrants receive the [Registration Approved Email](/email-tags/registration-approved-email). Group members are updated together with the group billing record.
- **Unpublish** sets registrations back to **Pending**. This only applies to records which use the offline payment method.
- **Delete** permanently removes the records with their custom field and ticket data. Deleting a group billing record also deletes its members. Deleting a group member reduces the number of registrants and the amounts of the group. If you only want to release the places and keep the history, [cancel the registration](/registrants-management/cancel-registrations) instead.
