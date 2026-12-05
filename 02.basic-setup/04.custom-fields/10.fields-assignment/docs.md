---
title: 'Fields Assignment'
media_order: fields-assignment.png
routes:
    default: "/basic-setup/custom-fields/fields-assignment"
    aliases:
        - "/plugins/fields-assignment"
taxonomy:
    category: [docs]
---

Use **Events Booking - Fields Assignment** to choose an event's registration fields while editing the event, instead of opening each custom field separately.

## Requirements

- Create and publish the [custom fields](/basic-setup/custom-fields) first.
- Set **Custom Fields Assignment** to **Only Events** under **Events Booking -> Configuration -> General**. With any other value, the plugin's tab is not shown.

## Assign Fields

1. Go to **System -> Plugins** and enable **Events Booking - Fields Assignment**.
2. Add or edit an event and open the **Fields Assignment** tab.
3. Select the fields for this event and save.

![fields-assignment](fields-assignment.png "fields-assignment")

Fields assigned to all events are shown checked and cannot be cleared here. The same applies to a field assigned to all events except some, unless this event is one of the exceptions. To change those rules, edit the custom field. Fields assigned to particular events can be selected or cleared.

The tab is not shown on child events. The plugin setting **Show On Frontend** (default **No**) adds it to the frontend event submission form.

Open the registration form of the event to check that the expected fields appear. See [custom fields assignment](/basic-setup/custom-fields/custom-fields-assignment) for the underlying rules.
