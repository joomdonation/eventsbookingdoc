---
title: 'Display Registrants List'
media_order: 'registrants-list.png,view-registrants-list-permission.png'
taxonomy:
    category: [docs]
---

You can display who has registered for an event on the frontend, for example the attendees of a members' meeting.

<a id="enable-viewing-registrants-list"></a>

## Give Permission to View the List

Go to **Events Booking -> Configuration** (or another Events Booking page in the administrator area), click **Options** in the toolbar, open the permissions, select the user group, and set **View Registrants List** to **Allowed**. Joomla permissions are inherited. For example, if you grant this permission to **Public**, child groups such as Registered, Editor, and Publisher receive it too.

![view-registrants-list-permission](view-registrants-list-permission.png "view-registrants-list-permission")

Without the permission, guests who open the list are asked to log in, and logged-in users see nothing.

**Think about privacy before you allow the public to view registrants.** The permission applies to the lists of all events.

## How Users Can View the Registrants List of an Event

### From the Event Properties

Go to **Events Booking -> Configuration**, open the **Themes** tab, and set **Show List Of Registrants** to **Yes**. Users with permission can then click **[View List]** next to the number of registered users, for example on the event details page. The number itself must be displayed, which is controlled by **Show Number Registered Users**.

### From a Menu Item

Create an Events Booking menu item of type **Registrants List** and choose the **Event**. With **Registration Status** you can limit the list:

| Value | Records listed |
| --- | --- |
| **All** | Paid registrations and pending offline payment registrations. |
| **Paid** | Paid registrations only. |
| **Pending** | All pending registrations, including those where an online payment was not completed. |

![Public Registrants List](registrants-list.png)

### At the Bottom of the Event Details Page

Enable the [Events Booking - Registrant List plugin](/frontend-items/attendee-lists/registrants-list).

Apart from a menu item with a **Registration Status** selected, these lists contain paid and pending offline payment registrations.

## Control What Information Is Displayed

To show a field, go to **Events Booking -> Custom Fields**, edit the field, and set **Show On Public Registrants List** to **Yes**. On a new installation, **First Name** and **Last Name** are shown. The field's **Access** level applies too.

Other settings are in **Events Booking -> Configuration**, **Themes** tab, **Public Registrants List** section:

| Setting | Purpose |
| --- | --- |
| **Include Group Billing Records In Public Registrants List** | Whether the person who made a group registration is listed. It can be excluded only when group members are included. |
| **Include Group Members Records In Public Registrants List** | List each group member. |
| **Show NUM** | Number the rows. |
| **Show Number Registrants** | Show the number of places of each registration. If not set to Yes or No, the column appears when a registration has more than one place. |
| **Show Registration Date** | Show when the person registered. |
| **Show Ticket Types** | Show the tickets purchased. |
| **Show Registration Status** | Show the status of each registration. |
| **Registrants Per Page** | Number of records per page. |

<a id="sort-registrants-list"></a>

## Sort the Registrants List

The latest registrations appear first. To change the order, use these settings in the **Public Registrants List** section:

- **Order By**: Order by ID, registration date, registration status, a core field such as first name, or a searchable custom field. To make your own custom field available here, use the [Make field sort and searchable](/tools#make-field-sort-and-searchable) tool.
- **Order Direction**: Ascending or descending.
