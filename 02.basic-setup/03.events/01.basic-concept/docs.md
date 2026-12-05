---
title: 'Basic Concept'
taxonomy:
    category:
        - docs
media_order: 'events.png,events_filter.png'
---

An event describes what is happening, when and where it takes place, and how visitors can register. Each event has its own price, capacity, registration settings, and registrants. You can also publish events simply to display them on your calendar.

## How Events Are Organized

Each event has one main [category](/basic-setup/categories) and can have additional categories. These list the same event in several places; they do not create extra capacities or registration lists. The main category supplies shared defaults for selected settings. A [location](/basic-setup/locations) is a reusable venue and is optional.

One event can cover several days with one booking. A [recurring series](/basic-setup/events/recurring-events) creates separate event records for separately bookable dates, each with its own capacity and registrants.

[Event custom fields](/basic-setup/events/event-custom-fields), such as speaker and duration, describe an event. [Registration custom fields](/basic-setup/custom-fields), such as dietary requirements, collect information from people booking it.

## Choose a Registration Workflow

Choose the workflow in **Events Booking -> Configuration** before setting up your events.

| Workflow | When to use it | Main choices |
| --- | --- | --- |
| Individual and group registration | Visitors book one event at a time. | Leave **Activate Shopping Cart** set to **No**. Choose the allowed **Registration Type** for each event. |
| Shopping cart | Visitors book places for several events and pay in one checkout. | Set **Activate Shopping Cart** to **Yes**. Review **Collect Members Information In Shopping Cart** if you need details for each attendee. |

For individual and group registration, **Register (Individual)** books one place and **Register (Group)** books several places for the same event. Group registration can collect each attendee's details or just the booking person's details and the number of places. Review **Collect Members Information In Group Registration**, including the override on the event's **Options** tab.

For example, a workshop that accepts both single attendees and company teams can use **Both Individual and Group Registration**. A conference with several separately bookable sessions may suit the cart workflow. The workflow is a site setting; it is not chosen separately for each event.

In the shopping cart workflow, **Collect Members Information In Shopping Cart** controls attendee details. It appears in Configuration when **Activate Shopping Cart** is **Yes** and defaults to **No**, so checkout collects only the booking person's details. Set it to **Yes** to show a separate attendee form for each place booked for each event in the cart. The group registration setting and its event override do not control cart checkout.

For example, if a visitor books two places for one workshop and one place for another, enabling this option asks for details of three attendees.

See [Custom Fields](/basic-setup/custom-fields) to choose the information collected from the booking person and attendees.

## Common Event Choices

| Requirement | Setup |
| --- | --- |
| Free event | Set **Price** to **0** and leave paid extras or late fees unconfigured. For individual/group registration, choose **Free Events Registration Status**: **Paid** accepts registrations immediately; **Pending** requires approval. |
| Paid event | Enter **Price** and configure the [payment plugins](/basic-setup/payment-plugins) you want to offer. Check tax and discounts before taking payments. |
| Calendar entry without registration | Set **Registration Type** to **Disable Registration**. |
| Registration on another website | Enter the destination in **Custom Registration Handle URL** and test the frontend registration link. Bookings made on that site are managed there. |
| Separate bookable dates with the same details | Use [Recurring Events](/basic-setup/events/recurring-events). Each occurrence has its own capacity and registrants. |
| Date to be confirmed | Set the start date to **31 December 2099**, with time **00:00** (the internal value is **2099-12-31 00:00:00**). This is the special value for an undated event. |

When the cart is enabled, the individual-only and group-only choices do not determine the cart's booking workflow. **Disable Registration** still prevents registration.

## Visibility and Registration Are Separate

**Published**, **Access**, **Hidden**, **Publish Up**, and **Publish Down** affect whether visitors can find or view an event. **Registration Access**, **Registration Start Date**, **Cut Off Date**, and remaining capacity affect whether they can register.

For example, publish a workshop now so visitors can read about it, but set **Registration Start Date** to a future date to open bookings later. Leave **Cut Off Date** empty to close registration at the event start, or enter an explicit deadline. Setting an end date does not by itself extend registration to that date.

**Hidden** removes an event from normal event lists. Visitors with its direct link can still access it when their access level permits, so use **Access** or **Registration Access** when you need account-based restrictions.

## Open Events Management

Go to **Events Booking -> Events -> Events**.

![Events management navigation, filters, and registrant links](events.png?crop=0,105,1815,635)

[View the full Events management screenshot](events.png).

Use search and the category, location, status, and date filters to find an event. Click its title to edit it, or click **New** to [create an event](/basic-setup/events/add-new-event). Publishing an event does not automatically create a Joomla menu item; use an Events Booking menu item to display your calendar or event list.

## Display Past Events On Events Management Screen

The Events management screen hides past events by default. Change **Hide Past Events** to **Events Filter** to remove that restriction. Clear other filters if the event is still missing. **Hide Children Events** is useful for finding the parent of a recurring series.

These administrator filters do not change what visitors see on the frontend.

![Past-event and child-event filter choices](events_filter.png?resize=650)

For capacity counting, price rules, publication settings, and the form reference, see [Add New Event](/basic-setup/events/add-new-event).
