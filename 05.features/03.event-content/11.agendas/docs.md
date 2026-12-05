---
title: Agendas
media_order: 'agendas_display.png,agendas.png'
routes:
    default: "/features/event-content/agendas"
    aliases:
        - "/plugins/agendas"
taxonomy:
    category: [docs]
---

Use **Events Booking - Agendas** to publish a programme, such as session times and topics, on the event details page. See the **Agendas** section of the [online demo](https://demo.joomdonation.com/eventsbooking/features/advanced-features/agendas-speakers-sponsors).

## Add An Agenda

1. Go to **System -> Plugins** and enable **Events Booking - Agendas**.
2. Add or edit an event and open the **Agendas** tab.
3. Add one row for each agenda item and enter **Time**, **Title**, and **Description**. For example: `09:00 - 09:30`, `Welcome`, `Registration and coffee`.
4. Save the event and view its details page. Items appear in the order of the rows.

![agendas](agendas.png "agendas")

![Agendas displayed in frontend](agendas_display.png)

## Plugin Settings

- **Use HTML editor for description:** use an editor for item descriptions. Default: **No**.
- **Output Position:** **Before register buttons** (default) or **After register buttons** (shown in tabs when several plugins use this position).
- **Subform Layout:** layout of the entry form.
- **Show On Frontend:** show the tab on the frontend event submission form. Default: **No**.
- **Enable Setup Agendas For Children Events:** let each child event have its own agenda. When it is **No** (default), child events show the parent's agenda.
