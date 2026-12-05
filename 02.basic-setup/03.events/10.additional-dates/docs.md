---
title: 'Additional Dates'
routes:
    default: "/basic-setup/events/additional-dates"
    aliases:
        - "/plugins/additional-dates"
taxonomy:
    category: [docs]
---

Use **Events Booking - Additional Dates** to offer one event on several dates which you enter by hand, without creating each event with **Save As Copy**. For example, a training course held on 3 March, 17 March, and 21 April. See the [online demo](http://joomdonationdemo.com/eventbooking/features/advanced-features/multiple-dates).

If the dates follow a regular pattern, such as every Monday, use recurring events instead. With this plugin you choose each date.

## Add Dates To An Event

1. Go to **System -> Plugins** and enable **Events Booking - Additional Dates**.
2. Add or edit the main event and open the **Additional Dates** tab.
3. For each extra date, enter **Event Start Date**. Complete **Event End Date**, **Registration Start Date**, **Cut Off Date**, **Cancel Before Date**, **Location**, and **Capacity** as needed. A row without a start date is ignored.
4. Save the event.

![Additional Dates Plugin](additional_dates.png)

## Parent And Child Events

The event you edit becomes the **parent** event. Every additional date is saved as a separate **child** event, with its own registrations and capacity. The parent keeps its own date. The **Additional Dates** tab is not shown when you edit a child event.

To let visitors choose a date from the main event page, go to **Events Booking -> Configuration -> General** and set **Show Children Events In Parent Event Detail Page** to **Yes**. Child events are then listed on the parent's page and hidden from event lists, and visitors register for one of the listed dates. Use **Show Max Number Of Children Events** to control how many are listed. If you want to offer the parent's own date this way as well, add it as one of the additional dates.

## Change Or Remove Dates

When you edit an existing parent event, the **Update Data From Main Event** checkbox controls whether saving copies the main event's data to the additional dates.

- **Checked:** details such as title, descriptions, price, categories, registration settings, publishing status, **Location**, and **Capacity** are copied from the main event. This replaces a different location or capacity entered for an individual date.
- **Unchecked:** the details of the child events are not replaced by those of the main event. The values entered on the **Additional Dates** tab are still saved.

Clear the checkbox before saving if individual dates have their own location, capacity, or other changes.

**Removing a row deletes that child event.** Do not remove a date which already has registrations. Unpublish the child event instead.

## Plugin Settings

| Setting | Default | Purpose |
| --- | --- | --- |
| **Max Number Dates** | 3 | Number of empty date rows prepared for a new event. |
| **Show On Frontend** | No | Show the tab on the frontend event submission form. Date, location, and capacity fields which are disabled for frontend submission are not shown. |
| **Subform Layout** | Repeatable Table | Layout of the date entry form. |
| **Default Update Data From Main Event Checkbox Status** | Checked | Initial state of the **Update Data From Main Event** checkbox. |

After saving, check that each date appears in the event list (or on the parent page) with the expected date, location, and capacity.
