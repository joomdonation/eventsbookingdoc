---
title: 'Customize Event Form'
taxonomy:
    category:
        - docs
media_order: backend-submit-event-form.png
published: true
---

Simplify the administrator event form by hiding fields and tabs your team does not use. For example, a site offering free workshops may not need discount settings, while a team using shared email templates may not need the **Messages** tab for every event.

## Choose the Fields Administrators Need

1. Go to **Events Booking -> Configuration** and open **Backend Submit Event Form**.
2. Keep the fields needed for your event workflow visible, such as location, registration dates, capacity, and access settings.
3. Hide optional fields or tabs that your administrators do not need, then save Configuration.
4. Reopen an event to check the resulting form.

![backend-submit-event-form](backend-submit-event-form.png "backend-submit-event-form")

These settings change the administrator form. Use **Submit Event Form Fields** separately for frontend event submission. Enabling a form field does not enable its underlying feature; for example, recurrence also requires **Activate Recurring Events**.

Hiding a field is not a way to clear its saved value or turn off the related feature. Review existing event settings before hiding fields that affect registration, pricing, or publication.

## Check the Result

Open both a new event and an existing event. Confirm that administrators can still set the dates, price, capacity, and registration permissions they need. Save a test event and verify its frontend details and registration form.

If a setting is missing later, return to **Backend Submit Event Form** to make it visible again. See [Add New Event](/basic-setup/events/add-new-event) for the field reference.
