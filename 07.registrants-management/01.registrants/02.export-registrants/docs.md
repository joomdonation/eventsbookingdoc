---
title: 'Export Registrants'
media_order: 'export-xlsx.png,export-registrants-settings.png,export-templates-management.png,new-export-template.png,select-export-template.png'
visible: true
routes:
    default: "/registrants-management/export-registrants"
taxonomy:
    category: [docs]
---

Use **Export -> Export (XLSX)** in the Registrants Management toolbar to export registrants to an Excel file.

- To export **selected registrants**, select their checkboxes first. Only those records are exported.
- Otherwise, all records which match the active filters are exported. For example, you can filter by category, event, registration status, check-in status, date range, or search keyword.

![export-xlsx](export-xlsx.png "export-xlsx")

If you prefer CSV files, change **Export Data Format** in **Events Booking -> Configuration**.

## Export Settings

Go to **Events Booking -> Configuration** and open the **Export Registrants Settings** tab.

### Choose the Type of Records
If you use group registration, review these two options:

- **Export Group Billing Records**: set to **Yes** to include group billing records.
- **Export Group Member Records**: set to **Yes** to include group member records.

These settings are independent of the ones which control the records displayed on the screen.

### Exclude Statuses and Set the Order
- **Export Exclude Status**: registrations with the selected statuses are left out of the Excel export.
- **Order By** and **Order Direction**: control the order of the rows. By default, records are ordered by ID, ascending.

### Choose the Columns
- On the same tab, choose which standard fields to include.
- To exclude a custom field, go to **Events Booking -> Setup -> Custom Fields**, edit the field, and set **Hide On Export** to **Yes**.

![export-registrants-settings](export-registrants-settings.png "export-registrants-settings")

Tip: select an event before exporting so that the file only contains the custom fields of that event. A column for each ticket type is also added when the selected event uses ticket types.

## Export Templates
Use export templates if you need different sets of columns, or a different column order, for different purposes.

### Set Up Export Templates

Go to **Events Booking -> Setup -> Export Templates**. Create as many templates as you need and choose which fields to include and in what order.

![export-templates-management](export-templates-management.png "export-templates-management")

![new-export-template](new-export-template.png "new-export-template")

### Export With a Template
Once at least one template is published, **Export (XLSX)** asks you to choose a template. Select the default template (which uses the settings above) or one of your templates, then click **Process**.

![select-export-template](select-export-template.png "select-export-template")

## Other Exports
The **Export** menu also contains [Export (PDF)](/registrants-management/export-registrants-pdf), [Export Invoices](/registrants-management/export-invoices), and [Export Tickets](/registrants-management/export-tickets), depending on the features you have enabled.
