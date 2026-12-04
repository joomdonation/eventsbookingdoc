---
title: 'Recurring Events'
media_order: 'monthly-recurring-by-days-in-week.png,update-children-events.png,daily-recurring-event.png,weekly-recurring-event.png,monthly-recurring-by-days-in-month.png'
taxonomy:
    category:
        - docs
---

Use recurring events for separate bookable occurrences of the same event, such as a workshop offered every Monday. Events Booking creates a parent event and child events for the other dates. Each occurrence has its own capacity and registrants; registering for one date does not register someone for the whole series.

For a single course attended over several days with one booking, use an event with a start and end date instead. Use recurrence when visitors should choose and book individual dates.

**Events Booking** supports four recurrence types.

1. **Daily**: Events recur **every X days**.
2. **Weekly**: Events recur on **selected days of the week every X weeks**.
3. **Monthly By Days In Month**: Events recur on specific dates, such as the 15th and 17th, every X months.
4. **Monthly By Day In Week**: Events recur on a **First**, **Second**, **Third**, **Forth**, **Fifth** or **Last** weekday (Sunday, Monday, Tuesday...) every X months.

Before you create a recurring event, review the following settings.

1. Go to **Events Booking -> Configuration** and set **Activate Recurring Events** to **Yes**.
2. Create a new event. The **Recurring Settings** section is on the **Basic Information** tab, and **Repeat Type** is **No Repeat** until you choose a pattern. The section is not offered when you edit an existing single event or a child event. Set the start date and time to the first intended occurrence. For weekly or monthly patterns, make sure that date matches the selected weekday or date pattern.
3. Choose a positive **Interval** and one stopping rule: **Repeat Until** for a last date, or **Repeat Count** for the total number of occurrences. **Repeat Count** takes precedence if both are entered. For example, a daily event with **Repeat Count** set to **3** creates three occurrences in total, including the first date.
4. Each child event has its own settings and registrants. Editing one child event does not affect the others. Review the update guidance below before applying parent changes to children.

Dates in the screenshots are examples; use the dates for your own series. For a simple test, use **Daily**, **Interval** **1**, and **Repeat Count** **3**. Save the event and confirm that three dates appear before creating a longer series.

## Create Daily Recurring Events

Choose this option to repeat an event **every X days**. In addition to the fields in [Add New Event](/basic-setup/events/add-new-event), set the following options.

1. **Repeat Type**: Select **Daily**.
2. **Interval**: Enter 1 to repeat daily, 2 to repeat every two days, and so on. For example, if the event starts on Monday and you enter 2, it repeats on Wednesday, Friday, Sunday, and so on.
3. As with other recurrence types, select a date for **Repeat Until** or enter a positive integer in **Repeat Count**.

![Daily Recurring Events Settings](daily-recurring-event.png)

## Create Weekly Recurring Events

Choose this option to repeat an event on selected weekdays **every X weeks**. For example, you can repeat on Mondays and Thursdays every week or every two weeks.

1. **Repeat Type**: Select **Weekly**.
2. **Interval**: Enter 1 to repeat every week, 2 to repeat every two weeks, and so on.
3. Select each weekday when the event should occur. For example, select Mon and Wed to repeat the event on Mondays and Wednesdays at the interval you set.
4. As with other recurrence types, select a date for **Repeat Until** or enter a positive integer in **Repeat Count**.

The example below repeats on Mondays and Wednesdays every two weeks from the event start date through **27 Feb 2025**.

![Weekly Recurring Events settings](weekly-recurring-event.png)

## Create Monthly By Days In Month Recurring Events

Choose this option to repeat on particular dates every X months, such as the 10th and 15th of every month.

1. **Repeat Type**: Select **Monthly By Days In Month**.
2. **Interval**: Enter an integer to set how often the event repeats. Enter 1 to repeat every month, 2 to repeat every two months, and so on.
3.  In **On**, enter the dates of the month separated by commas. For example, enter **10,20** to repeat on the 10th and 20th at the interval you set.
4. As with other recurrence types, select a date for **Repeat Until** or enter a positive integer in **Repeat Count**.

![Monthly recurring by days in month settings](monthly-recurring-by-days-in-month.png)

## Create Monthly By Day In Week Recurring Events

Choose this option to repeat on a **First**, **Second**, **Third**, **Forth**, **Fifth**, or **Last** weekday of the month at the interval you set.

1. **Repeat Type**: Select **Monthly By Day In Week**.
2. **Interval**: Enter an integer to set how often the event repeats. Enter 1 to repeat every month, 2 to repeat every two months, and so on.
3. In **On**, choose the occurrence (**First**, **Second**, **Third**, **Forth**, **Fifth**, or **Last**) and the weekday in the two dropdowns.
4. As with other recurrence types, select a date for **Repeat Until** or enter a positive integer in **Repeat Count**.

The example below repeats on the first Wednesday of every second month from the event start date through 27 Feb 2025.

![Monthly recurring event by day in week](monthly-recurring-by-days-in-week.png)

## Update Information Of Children Events

Use **Update Children Events** to copy supported settings from the parent to its children. These include:

- Title, descriptions, image, location, main and additional categories, and published state.
- Price, price text, tax rate, group registration rates, capacity, and group size limits.
- Registration type, access levels, payment methods, and currency.
- Coupon, waiting list, member information, and duplicate registration choices.
- Sender and notification addresses, and registration messages.

Each child keeps its own date but takes the parent's start time. Its end date, registration start date, cut-off date, publication dates, and other deadlines such as **Cancel Before Date** are recalculated from the parent's dates, and its alias is generated again. This overwrites changes you made to those settings on individual children. Leave the checkbox unselected when you want to keep child-specific changes.

Not every setting is copied. For example, **Featured**, **Hidden**, **Event Password**, **Private Booking Count**, **Fixed Group Price**, **Late Fee Amount**, and the terms and conditions settings on existing children are not updated. Edit those on each child that needs the change.

Changing the recurrence pattern while updating children can also create new occurrences and remove dates no longer in the pattern. A child is kept if it has registrations other than incomplete online payments, including offline payment registrations that are still Pending, so do not assume the resulting series exactly matches the new pattern. Review the existing dates and bookings first, particularly for a series already accepting registrations.

To apply a shared change:

1. Go to **Events Booking -> Events -> Events**.
2. Find and open the parent event.
3. Select the **Update Children Events** checkbox.
4. Click **Save** in the toolbar.

Events Booking copies the supported settings to child events whose dates match and adjusts the series according to the recurrence pattern. The screenshot below shows where to find **Update Children Events**.

![Update children events](update-children-events.png)

## Check the Generated Series

1. On Events management, remove **Hide Children Events** if necessary so you can see each occurrence. Check the first and last dates and the total number of events.
2. Open a child event and check its start and end times, **Registration Start Date**, **Cut Off Date**, price, and capacity. Dates such as the cut-off are adjusted relative to each occurrence.
3. For monthly recurrence, check short months and months without the selected fifth weekday. Verify the generated dates rather than assuming these months will be skipped.
4. Open the series on the frontend and complete a test registration for one date. Confirm that the booking belongs to that occurrence.
5. After updating children, check several dates again and confirm that any intentional differences between occurrences remain as required.
