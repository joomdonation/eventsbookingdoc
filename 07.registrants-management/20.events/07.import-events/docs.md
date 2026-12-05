---
title: 'Import Events'
media_order: import_events.png
routes:
    default: "/registrants-management/events/import-events"
    aliases:
        - "/basic-setup/events/import-events"
taxonomy:
    category: [docs]
---

Import events from an **XLSX** or **CSV** file to create records in bulk or update events that already exist. For example, you can prepare a season's workshops in a spreadsheet, or export existing events, change their prices, and import the changes.

Import writes directly to event records. Back up your site's data and keep an untouched copy of the export before updating existing events. Start with a small file and check the result before importing the whole list.

## Prepare events Data

Download [sample_import_template.xlsx](sample_import_template.xlsx) to start with the most important fields. It contains one worksheet with 13 columns and two example events: a paid workshop and a free question-and-answer session.

Before importing the template:

1. Replace the sample events with your own, or delete any example rows you do not need. Keep the exact column names in the first row.
2. Replace **Workshops** in **category** with the ID or exact name of a category on your site, or create a category with that name first.
3. Leave **location** empty if no venue is needed, or enter the ID or exact name of an existing location.
4. Replace the example dates and times. The date cells are formatted as text: keep the **YYYY-MM-DD HH:MM:SS** format rather than converting them to Excel dates.
5. Leave **id** empty to create new events. Both sample rows use **published = 0**, so imported events remain unpublished until you review and publish them.

Use one event per data row and keep only the event data worksheet in the workbook. The importer reads every worksheet, so do not add instruction sheets or extra example sheets. Save as **.xlsx** or **.csv**; the older **.xls** format is not accepted.

If you need fields beyond this compact template, create a representative event on your site and use **Export** from the toolbar actions menu on **Events Booking -> Events -> Events**. Use the export's column names and value formats. For bulk updates to existing events, start with an export so you retain the correct IDs and existing values.

The reference below includes the template columns and optional fields you can add from an event export.

| Column | How to prepare it |
| --- | --- |
| **id** | To update an existing event, use its actual ID from the same site. To create a new event, leave this cell empty or remove the column. Do not carry IDs from another site or invent IDs for new records. |
| **title** | Event title. Required for a new event. |
| **category** | ID or exact name of an existing main category. Required for a new event; IDs avoid ambiguity when names are repeated. Create categories before importing. |
| **additional_categories** | Existing category names or IDs, separated by a vertical bar with a space on either side: **Workshops &#124; Web Development**, or **3 &#124; 5**. |
| **location** | ID or exact name of an existing location. Create locations before importing; an unmatched name does not create a venue. |
| **event_date** | Start date and time. Required for a new event. Use the exported format, such as **2027-03-15 09:00:00**, rather than a spreadsheet date serial or a localized display value. |
| **event_end_date**, **registration_start_date**, **cut_off_date** | Other dates and times in the same format, or empty when no value is needed. |
| **individual_price** | Numeric base price, such as **100.00**, without currency symbols or thousands separators. **0** makes the base event price free. |
| **event_capacity** | Maximum number of places. **0** means unlimited capacity. |
| **image** | Path relative to the Joomla site root, such as **images/com_eventbooking/business.jpg**, or empty. Upload the image to that path before importing. Images are not uploaded inside the spreadsheet. |
| **registration_type** | **0** allows individual and group registration, **1** allows only individual registration, **2** allows only group registration, and **3** disables registration. Individual/group choices apply when the cart is disabled. |
| **short_description**, **description** | Summary for event lists and full details for the event page. |
| **published** | Use the value format in your export. **1** publishes an event; **0** leaves it unpublished. Check this column before making imported events visible. |

For image imports, Events Booking can generate a thumbnail when the referenced file exists. You can use **images/com_eventbooking** as in the example; the path must match the actual uploaded file.

For updates, distinguish a column you omit from a cell you leave empty: an included empty value can clear an existing setting. There are two exceptions to take care with:

- **Event custom fields:** when they are enabled, include a column with the current value for every defined event field. Any event field missing from the file is cleared on each imported event.
- **category:** keep this column in update files and fill it on every row with the intended main category. An empty cell can remove the main category assignment.

For example, to create two new workshops, use two rows with empty **id** values, an existing **category**, different **event_date** values, **individual_price** of **100.00**, and **event_capacity** of **20**. To update only existing workshops, retain and verify their original IDs.

## Import Events

1. Go to **Events Booking -> Events -> Import**.
2. In **Events File**, select your prepared XLSX or CSV file.
3. Click **Import Events** in the toolbar.
4. Review the reported number of imported events and any error message. New rows without a title, category, or start date can be skipped.

![Import Events](import_events.png "import_events")

## Check the Result

1. Find each event from your small test file. Remove date or publication filters if necessary.
2. For an update, confirm that the original ID remains and no duplicate event was created. For a new event, confirm that it has its own new ID.
3. Open the event and check category assignments, location, start and end times, price, capacity, publication, and any custom field values.
4. Check images and event details on the frontend, then complete a test registration to verify the booking amount and availability.
5. Import the remaining records only after the test gives the intended result.

Do not rerun a file with empty IDs without checking the first result: those rows create new events again. Importing event data does not move registrants, image files, attachments, or the site's complete configuration.
