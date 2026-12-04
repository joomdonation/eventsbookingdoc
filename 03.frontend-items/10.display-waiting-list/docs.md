---
title: 'Display Waiting List'
media_order: 'registrants-list.png,view-registrants-list-permission.png'
taxonomy:
    category:
        - docs
---

The public waiting list shows people waiting for an event place. It is a display feature: it does not enable waiting-list registration or promote applicants. Configure [Waiting List setup](/basic-setup/waiting-list) first.

<a id="enable-viewing-registrants-list"></a>

## Display a Waiting List Link

1. Go to **Events Booking -> Configuration -> Themes**.
2. Set **Show Number Waiting List** and **Show List Of Waiting List** to **Yes**.
3. In the administrator toolbar, click **Options**, open **Permissions**, and grant **View Registrant List** to the intended user groups.
4. Save and inspect a full event with waiting-list entries as a member of that audience.

![View registrant list permission](view-registrants-list-permission.png)

The standard event-properties display offers the waiting-list count/link when the event has limited capacity, is full, has waiting applicants, and registration is not disabled. Its appearance also depends on the selected event layout. A list link should not be expected on an empty or unlimited-capacity event.

<a id="control-what-information-is-displayed-on-registrants-list"></a>

## Review the Audience and Fields

The waiting list uses the same **View Registrant List** permission and **Show On Public Registrants List** field settings as the [public registrant list](/frontend-items/display-registrants-list). Granting the permission to **Public** can expose selected applicant details to guests. Review names and any additional fields, including email or phone fields, before enabling public viewing.

Joomla permission inheritance still applies. Test as a guest and as an ordinary account rather than only as an administrator.

Waiting-list entries are displayed in registration ID order, earliest first. Group billing/member inclusion follows the public-list configuration; a group row and its attendee rows do not necessarily represent separate bookings.

## Embed the Waiting List in Event Details

Enable **Events Booking - Waiting List** under **System -> Plugins** to display waiting applicants within event details. The plugin requires the event's waiting-list feature and the viewer's list permission. Follow the [Waiting List plugin guide](/plugins/waiting-list) for its display settings.

## Check the Result

Create a small test event, fill its places, and join the waiting list with test data. Check that the list contains waiting applicants rather than confirmed registrations, that only intended fields appear, and that users outside the intended audience cannot view it.

Displaying an applicant's name does not promise a place. Notifications and automatic promotion are configured separately under [Waiting List setup](/basic-setup/waiting-list).
