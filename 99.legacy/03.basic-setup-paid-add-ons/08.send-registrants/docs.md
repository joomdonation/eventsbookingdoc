---
published: true
title: "Email a Registrant List"
routes:
    default: "/basic-setup/paid-add-ons/send-registrants"
visible: false
searchable: false
taxonomy: {}
redirect: "/registrants-management/events/send-registrants"
---

Use this feature to email an event’s registrant list as an Excel file to administrators. The event owner also receives the list if **Send Notification Email To Event Creator** is set to **Yes**.

1. Go to **Events Booking** -> **Emails & Messages**, look at **Registration Email Messages** tab, configure subject and body of the email:

- Send Registrants List Email Subject
- Send Registrants List Email Body

Use the [Event Information Tags](/email-tags/common-tags#event-information-tags) to include event details. Use [TOTAL_REGISTRANTS] to include the total number of registrants.

2. Go to Events Booking -> Events, select the checkboxes for the events, and click **Actions -> Send Registrants** in the toolbar.

Events Booking exports each event’s registrants to a separate Excel file. It sends the file to the addresses in Notification Emails in the event or in Events Booking configuration, and to the event creator if you enabled that option.