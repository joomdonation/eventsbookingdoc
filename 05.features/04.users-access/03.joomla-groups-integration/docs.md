---
title: 'Joomla Groups Integration'

media_order: joomla-groups-integration.png
routes:
    default: "/features/users-access/joomla-groups-integration"
    aliases:
        - "/plugins/joomla-groups-integration"
taxonomy:
    category: [docs]
---

Use **Events Booking - Joomla Groups** to add the registrant's Joomla account to user groups when they register. You can then use Joomla access levels and permissions to give those groups access to restricted content, for example course materials for paying students.

## Requirements

The plugin changes Joomla accounts, so the registration must be linked to one. The registrant must be signed in, or an account must be created during registration (**User Registration Integration**). Guest registrations without an account are not affected.

## Set Up

1. Create the user groups and the access levels which use them in Joomla.
2. Go to **System -> Plugins** and enable **Events Booking - Joomla Groups**.
3. Add or edit an event, open the **Joomla Groups Settings** tab, and select the groups in **Assign to Joomla Groups**.
4. Save the event.

![joomla-groups-integration](joomla-groups-integration.png "joomla-groups-integration")

## Plugin Settings

| Setting | Default | Purpose |
| --- | --- | --- |
| **Default User Groups** | None | Used for events which have no groups selected. If you select groups here, they apply to **every** such event. |
| **Assign Offline Payment Registrants** | No | **Yes** assigns the groups as soon as an offline payment registration is submitted. **No** waits until it is marked as paid. |
| **Remove From Groups When Registration Cancelled** | No | Remove the event's groups when the registration is cancelled. |
| **Show On Frontend** | No | Show the tab on the frontend event submission form. |

Event settings take priority over **Default User Groups**.

## When Groups Change

- Paid registrations, including completed online payments, free registrations with paid status, and registrations later marked as paid: the groups are added.
- Offline payment registrations: see **Assign Offline Payment Registrants**. This setting also applies to waiting list registrations, which are stored with an offline payment method. With **Yes**, a signed-in person who joins the waiting list receives the groups, so keep **No** if the groups grant paid access.
- Shopping cart: the groups of all events in the cart are added to the account of the person checking out.
- Group registration: the person completing the registration receives the groups. Group members receive them only if they have their own accounts, see [Group Member Account](/features/users-access/group-member-account).
- Cancellation: with removal enabled, a group is kept if the user has another paid registration for an event which grants it. The plugin cannot know whether you also assigned a group by hand, so use groups reserved for this purpose. Deleting a registration record does not remove groups.

To assign groups at check-in instead, use [Assign Checked-in Registrants To User Groups](/features/users-access/assign-checked-in-registrants-to-user-groups).

## Check The Setup

Register with a test account, complete payment, and check the account's groups under **Users -> Manage**.
