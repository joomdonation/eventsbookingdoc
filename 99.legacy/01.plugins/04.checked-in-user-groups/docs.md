---
title: 'Checked-in User Groups'

published: false
media_order: 'checked-in-user-groups.png,checked-in-user-groups-plugin-params.png'
routes:
    default: "/plugins/checked-in-user-groups"
visible: false
searchable: false
taxonomy: {}
---

>>> This is an older, unpublished page about the same plugin. See [Assign Checked-in Registrants To User Groups](/features/users-access/assign-checked-in-registrants-to-user-groups) for the current instructions.

The **Events Booking - Assign Checked In Registrants To User Groups** plugin assigns registrants to selected user groups after check-in. You can then use Joomla access control to give those groups access to restricted resources.

- Go to **System -> Plugins**, find and enable **Events Booking - Assign Checked In Registrants To User Groups**.
- Set the plugin parameter **Default User Groups**. Checked-in registrants of events without their own selection are assigned to these groups.

![checked-in-user-groups-plugin-params](checked-in-user-groups-plugin-params.png "checked-in-user-groups-plugin-params")

- To use different groups for a particular event, edit the event, open the **Checked In Registrants Settings** tab, and set **Assign to Joomla Groups**. This overrides **Default User Groups**.

![checked-in-user-groups](checked-in-user-groups.png "checked-in-user-groups")
