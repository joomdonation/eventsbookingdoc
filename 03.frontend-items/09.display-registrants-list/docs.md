---
title: 'Display Registrants List'
media_order: 'registrants-list.png,view-registrants-list-permission.png'
taxonomy:
    category:
        - docs
---

An event's public registrant list lets authorized visitors see who has booked. Use it for attendee networking or a visible participant list. It is separate from [frontend registrant management](/frontend-management/manage-registrants), which gives staff management actions.

Choose the audience and displayed information before enabling the list. Granting access to **Public** lets guests view the selected attendee fields.

<a id="enable-viewing-registrants-list"></a>

## Allow the Intended Audience

1. Go to **Events Booking -> Configuration -> Themes** and set **Show List Of Registrants** to **Yes** to offer the event's list link.
2. Click **Options** in the administrator toolbar and open **Permissions**.
3. Select the intended user group and set **View Registrant List** to **Allowed**. Save.
4. Check Joomla's calculated permission for that group. Permissions are inherited; an explicit Denied can prevent access despite another Allowed setting.

![View registrant list permission](view-registrants-list-permission.png)

The permission controls access to the public list. Hiding its link alone is not an access restriction. Test with a guest and an ordinary account from each intended audience.

<a id="control-what-information-is-displayed-on-registrants-list"></a>

## Choose the Displayed Information

Under **Events Booking -> Custom Fields**, edit each field you intend to display and set **Show On Public Registrants List** to **Yes**. Review the field's **Access** too. The public list uses these choices for names as well as additional registration fields; do not assume every installation displays the same default columns.

Avoid exposing email addresses, phone numbers, addresses, or sensitive answers unless that display is intended for the selected audience. Check the actual list after changing field settings, including the [waiting list display](/frontend-items/display-waiting-list), which shares these controls.

Under **Configuration -> Themes -> Public Registrants List**, review:

- **Include Group Billing Records In Public Registrants List**: include the person making a group booking.
- **Include Group Members Records In Public Registrants List**: include separate attendee records when collected.
- The available column controls for registration date, number of registrants, ticket types, and registration status.

Showing billing and member records together can show the organizer alongside the attendee records. Check the result with a group booking instead of treating row count as the number of places booked.

<a id="how-users-can-view-registrants-list-of-an-event"></a>

## Choose Where the List Appears

### From Event Lists and Details

Where the layout displays registered numbers, authorized visitors can use **[View List]** beside the number.

![Public Registrants List](registrants-list.png)

### From a Menu Item

Create an **Events Booking -> Registrants List** menu item and select **Event** on Details. Under Options, **Registration Status** offers **All**, **Pending**, or **Paid**.

With **All**, the normal list includes Paid registrations and Pending offline bookings; it is not a list of every status such as cancelled or waiting-list entries. Select **Pending** or **Paid** when that status-specific display is intended. The same viewing permission and public-field controls still apply.

### Inside Event Details

Enable **Events Booking - Registrant list** under **System -> Plugins** to embed the list in the event details page. See the [Registrant List plugin](/plugins/registrants-list) for its display settings.

<a id="sort-registrants-list"></a>

## Sort and Check the List

Under **Configuration -> Themes -> Public Registrants List**, choose **Order By** and **Order Direction**. The default is ID descending, putting the latest records first. Core fields can be selected for sorting; for a field you created, see [Make Field Sort and Searchable](/tools#make-field-sort-and-searchable) before selecting it.

Check names, extra fields, group records, status selection, and pagination while logged out and as an allowed user. A list used for networking should expose only the information you deliberately selected. For collecting interest in a full event, see [Waiting List setup](/basic-setup/waiting-list).
