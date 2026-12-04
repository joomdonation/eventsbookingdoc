---
title: 'How to use 24-hours date format?'
visible: true
---

Open **Events Booking -> Configuration** and review the **Date & Time Format** settings.

- In **Event Date Format**, use **H:i** for the time portion; for example, **m-d-Y H:i**.
- Set **Event Time Format** to **H:i** for the separate calendar event time.

These settings use PHP date-format characters. **H** is the 24-hour hour and **i** is minutes. See the [PHP date/time format reference](https://www.php.net/manual/en/datetime.format.php).

## Change Date Format for Full Calendar

Full Calendar's menu-item **Event Time Format** uses calendar/Moment-style tokens instead. Set it to **HH:mm** for a 24-hour clock. Do not copy PHP's **H:i** into that menu field.

See [Full Calendar: Date and Time Formatting](/frontend-items/full-calendar#date-and-time-formatting) for the view-specific settings. Save and check actual event times in each calendar view you offer.
