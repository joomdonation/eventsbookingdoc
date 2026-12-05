---
title: 'Import Registrants'
media_order: 'sample_import_template.xlsx,import-registrants.png'
routes:
    default: "/registrants-management/import-registrants"
taxonomy:
    category: [docs]
---

You can import registrants from an Excel (XLSX) or CSV file, for two purposes:

1. **Add registrations** collected outside Events Booking, for example when you migrate from another system.
2. **Update existing registrations**: export the data, change it in the file, and import it back.

Back up your database before a large import.

## Prepare the File

The easiest way to get a file with the correct column names is to download an import template:

1. Go to the Registrants Management screen and select an event in the event filter, so that the file contains the custom fields of that event.
2. Open **Registrants -> Import Template** in the Events Booking menu.

The template contains the registrations which match the current filters (or the records you selected), so at least one registration must exist. You can also look at [sample_import_template.xlsx](sample_import_template.xlsx).

The first row of the file contains the column names. Do not rename them. Prepare your data as follows.

| Column | What to enter |
| --- | --- |
| **id** | The ID of an existing registration to update it. Leave it empty to create a new registration. |
| **event_id** | Required. The ID of the event, not its title. Rows without it are skipped. |
| **register_date** | The registration date, in the **Date Format** set in Configuration. If empty, today is used. |
| **payment_method** | The payment method name, such as **os_paypal**, **os_offline**, or **os_authnet**. |
| **published** | A number: 0 = Pending, 1 = Paid, 2 = Cancelled, 3 = Waiting List. |
| Checkboxes and multiple select fields | Separate several values with a comma and a space, for example **Option 1, Option 2**. |

If the **id**, **event_id**, or **published** column is missing from the template, enable the corresponding field on the **Export Registrants Settings** tab in Configuration.

### Important When Updating Existing Registrations
- Keep **all custom field columns** of the event in the file. The custom field data of an updated record is replaced by the file content, so a missing or empty column clears that value. Fields with **Hide On Export** set to **Yes** are not included in the template; add their columns before importing.
- Keep the **register_date** column. Without it, the registration date is changed to today.

## Import the File

1. Open **Registrants -> Import** in the Events Booking menu.
2. Choose your file and click **Import Registrants** in the toolbar.
3. Check the number of imported records and verify the data.

![import-registrants](import-registrants.png "import-registrants")

Test with a few records first. For CSV files, the column separator must match the **CSV File Delimiter** setting in Configuration.
