---
title: 'Check-in/ Checkout Registrants'
media_order: 'checked_in_checked_out_multiple_registrants.png,checked-in-one-registrant.png'
routes:
    default: "/registrants-management/checkin-checkout-registrants"
taxonomy:
    category: [docs]
---

You can check registrants in and out manually from the administrator area, or [scan a QR code](/features/tickets-attendance-documents/check-in-registrants).

First enable the feature: go to **Events Booking -> Configuration** and set **Activate Checkin Registrants** to **Yes**. It is disabled by default. The Registrants Management screen then shows a **Checked In** column with the check-in or check-out time, and a check-in status filter.

## Check In Registrants

- **Several registrants**: select their checkboxes and click **Actions -> Check-in** in the toolbar.
- **One registrant**: click the icon in the **Checked In** column.
- **While editing**: open the registration, set **Checked In** to **Yes**, and save.

## Check Out Registrants

- **Several registrants**: select their checkboxes and click **Actions -> Check-out** in the toolbar.
- **One registrant**: click the icon in the **Checked In** column of a checked-in registrant.
- **While editing**: open the registration, set **Checked In** to **No**, and save.

## Group Registrations

- Checking out a group billing record from the list also checks out all of its members.
- **Actions -> Check-in** only checks in the records you select. To check in individual members, set **Include Group Members Records In Registrants Management** to **Yes** and select them.

![checked_in_checked_out_multiple_registrants](checked_in_checked_out_multiple_registrants.png "checked_in_checked_out_multiple_registrants")

![checked-in-one-registrant](checked-in-one-registrant.png "checked-in-one-registrant")
