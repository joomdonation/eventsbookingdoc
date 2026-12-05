---
title: 'Export Events'
media_order: 'events_list_on_2018-03-20.xlsx,export-events.png'
routes:
    default: "/registrants-management/events/export-events"
    aliases:
        - "/basic-setup/events/export-events"
taxonomy:
    category: [docs]
---

Export events when you need a spreadsheet for review, to prepare bulk changes, or as a starting point for an import. The export contains event data; it is not a complete backup of registrations, images, attachments, and the site's configuration.

## Choose What to Export

1. Go to **Events Booking -> Events -> Events**.
2. Apply search and filters to find the events you need. To include past events, change **Hide Past Events** to **Events Filter**.
3. Select event checkboxes if you only want particular events within those results. With no events selected, the export includes all matching results, across list pages.
4. Open the toolbar actions menu and choose **Export**.
5. Save the downloaded spreadsheet. The file format follows your site's export configuration.

Filters still apply when you select event checkboxes. If an expected event is missing, clear the selection and review the filters before exporting again.

![Export Events](export-events.png)

[Sample exported events](events_list_on_2018-03-20.xlsx)

The sample illustrates an export; use a fresh export from your own site when preparing data for import, because columns and custom fields can differ.

## Check the File

Open the spreadsheet and check the number of rows, event IDs, titles, categories, locations, and dates against Events management. Confirm that past events or child events are included when required.

If you plan to reimport changes, keep an untouched copy first. Retain IDs when updating the same records, or remove IDs when creating new records. See [Import Events](/registrants-management/events/import-events) for file preparation and a small test import.
