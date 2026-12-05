---
title: Sponsors
media_order: 'sponsors_display.png,sponsors.png'
routes:
    default: "/features/event-content/sponsors-plugin"
    aliases:
        - "/plugins/sponsors-plugin"
taxonomy:
    category: [docs]
---

Use **Events Booking - Sponsors** to display sponsor logos and website links on the event details page. See the **Sponsors** section of the [online demo](https://demo.joomdonation.com/eventsbooking/features/advanced-features/agendas-speakers-sponsors).

## Add Sponsors

1. Go to **System -> Plugins** and enable **Events Booking - Sponsors**.
2. Add or edit an event and open the **Sponsors** tab.
3. Add a row for each new sponsor with **Name**, **Logo**, and **Website**, or choose sponsors from other events in **Select Existing Sponsors**.
4. Save the event and view its details page.

![sponsors](sponsors.png "sponsors")

![Display Sponsors](sponsors_display.png)

Other events can select a sponsor which you entered here. Removing its row deletes the sponsor record, so it also disappears from those events.

## Plugin Settings

- **Thumb Width** and **Thumb Height:** when both are set, logos are resized when the event is saved.
- **Sponsors Layout:** **Default** or **Slider**, with additional slider settings.
- **Output Position:** **Before register buttons** (default) or **After register buttons**.
- **Order Sponsors By Name:** sort alphabetically. Default: **No**.
- **Link Target:** open sponsor websites in the same window or a new one.
- **Show On Frontend:** show the tab on the frontend event submission form. Default: **No**.

Child events (recurring or [additional dates](/basic-setup/events/additional-dates)) display the sponsors of their parent event, and do not have their own **Sponsors** tab.
