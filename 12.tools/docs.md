---
title: Tools
media_order: eventsbooking-tools.png
---

The **Tools** menu appears on the right of most Events Booking pages in the administrator area, including Events Booking -> Categories and Events Booking -> Events. The sections below explain when to use each tool.

Use these tools for a specific maintenance task. Some appear in the **Tools** menu; others are administrator URLs listed below. For each URL, replace `https://domain.com/administrator` with your site's administrator address, including any Joomla subfolder, and open it while logged in as an administrator with the required permissions.

Before a database change or file cleanup, back up the affected database and files. Direct tool URLs run the action when opened; do not expect a separate confirmation screen. For routine age-based cleanup, use the relevant [Scheduled Task](/scheduled-tasks) instead.

| Goal | Relevant tools |
| --- | --- |
| Repair or adjust stored data | Fix Database Schema, searchable custom fields, row-size repair, missing invoice numbers. |
| Refresh presentation | Purge URLs and resize event thumbnails. |
| Extend email reminders | Add fourth, fifth or sixth reminder fields, then configure the reminders. |
| Free storage | Remove generated documents or unused registration uploads; review each tool's scope first. |

![eventsbooking-tools](eventsbooking-tools.png "eventsbooking-tools")

<a id="fix-database-schema"></a>

## Tools -> Fix Database Schema
Use this tool if an Events Booking update fails or if you import data from a site running an older version of Events Booking. It updates the database schema to the latest version.

If an SQL error prevents you from opening Events Booking, use the following URL to run the tool directly. Replace https://domain.com/administrator with your site’s administrator URL.

https://domain.com/administrator/index.php?option=com_eventbooking&task=update.update

<a id="purge-urls"></a>

## Tools -> Purge URLs
Use this tool to clear Events Booking's stored URL mappings after a move or routing change. It clears the extension's URL cache without deleting events or registrations.

Go to **Tools -> Purge URLs**, then open the affected event links again. If a link is still incorrect, review the Joomla menu items and their fallback menu settings; clearing the cache does not repair a misconfigured menu item.

## Make field sort and searchable
By default, Events Booking lets you sort and search registrations by core fields such as first_name, last_name, and email. Use this tool to enable sorting and searching for a custom field.

The tool adds storage for the selected field to registration records, marks it searchable and copies existing answers. Choose the field deliberately and check its saved values and registration search results afterwards.

1. Log in to the administrator area of your site.
2. Open this URL https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.make_field_search_sort_able&field_id=100 and replace the following values.
- Replace https://domain.com/administrator with your site’s administrator URL.
- Replace 100 with the ID of the custom field you want to make searchable.

## Fix Row size too large error

On a multilingual site, additional database fields can contribute to a **Row size too large (> 8126)** error. These repair tools change database table storage and translated-field definitions. Back up the database and test the repair on a copy first; contact support if the error remains.

1. Log in to the administrator area of your site
2. Open the two URLs below and replace https://domain.com/administrator with your site’s administrator URL.
- https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.fix_row_size
- https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.fix_row_size2

## Resize Events Thumbnail

After changing the thumbnail size in **Events Booking -> Configuration**, use this tool to regenerate thumbnails for existing published events with an available image. It processes them in batches; allow the redirects to finish.

Use this tool to resize thumbnails for existing events without opening and saving each event individually.

1. Log in to the administrator area of your site
2. Open the URL below (replace https://domain.com/administrator with your site’s administrator URL)

https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.resize_thumb_images


## Generate Missing Invoice Number
If you enabled invoicing after accepting registrations, some records may be missing invoice numbers. This tool checks positive-amount billing/individual records with Paid status or Pending offline payment and assigns missing numbers where the invoice settings allow it. It does not renumber existing invoices or send emails.

1. Log in to the administrator area of your site
2. Open the URL below (replace https://domain.com/administrator with your site’s administrator URL)

https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.generate_missing_invoice_number

## Support Up To 6 Reminders

By default, you can configure up to three reminder emails per event. Use this tool to add more.

1. Log in to the administrator area of your site
2. To add a fourth reminder, open https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.add_fourth_reminder_fields
3. To add a fifth reminder, open https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.add_fifth_reminder_fields
4. To add a sixth reminder, open https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.add_sixth_reminder_fields

This tool requires Events Booking 4.7.0+. Replace https://domain.com/administrator with your site’s administrator URL.

After adding the fields, configure the new reminder intervals for the event and write their subjects and messages under **Emails & Messages**. The tool adds the settings; it does not send reminders. See [Email Reminders](/basic-setup/auto-reminder) and [Send Reminder Emails](/scheduled-tasks/send-reminder-emails).

## Remove PDF Invoices

Events Booking stores generated PDF invoices on your server. Follow the steps below to delete those files and free up storage.

This manual action removes generated PDF and spreadsheet invoice files from the invoice folder, regardless of age. It leaves registration records and invoice numbers in the database. Keep copies of documents you need to retain. For age-based cleanup, see [Delete Old PDF Invoices](/scheduled-tasks/delete-old-pdf-invoices).

1. Log in to the administrator area of your site
2. Open this URL https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.remove_pdf_invoices

Replace https://domain.com/administrator with your site’s administrator URL.

## Remove PDF Tickets

Events Booking stores generated PDF tickets on your server. Follow the steps below to delete those files and free up storage.

This removes all PDF files in the generated tickets folder, regardless of age. It does not cancel registrations. For routine cleanup, see [Delete Old PDF Tickets](/scheduled-tasks/delete-old-pdf-tickets).

1. Log in to the administrator area of your site
2. Open this URL https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.remove_pdf_tickets

Replace https://domain.com/administrator with your site’s administrator URL.

## Remove PDF Certificates

This removes all PDF files in the generated certificates folder, regardless of age. It does not delete registration records. For routine cleanup, see [Delete Old PDF Certificates](/scheduled-tasks/delete-old-pdf-certificates).

1. Log in to the administrator area of your site
2. Open this URL https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.remove_pdf_certificates

Replace https://domain.com/administrator with your site’s administrator URL.

## Remove All Invoice, Ticket, Certificate pdf files

Follow these steps to delete the PDF invoices, tickets, and certificates in one operation.

This removes PDF files from all three generated-document folders without an age filter. Save any copies you need before running it. Unlike the separate invoice tool, this combined action does not remove spreadsheet invoice files.

1. Log in to the administrator area of your site
2. Open this URL https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.clean_up_pdf_files

Replace https://domain.com/administrator with your site’s administrator URL.

## Remove orphan files
If you use a **File** custom field, uploads can remain after an abandoned registration. This manual tool removes uploads not retained by its registration-status checks, with no minimum file age. In particular, uploads attached to Pending online payments can be removed, so avoid running it while customers are completing payment.

For regular cleanup, prefer [Delete Orphan Files](/scheduled-tasks/delete-orphan-files), which has a configurable waiting period. Back up uploads you need to retain before either operation.

1. Log in to the administrator area of your site
2. Open the URL below (replace https://domain.com/administrator with your site’s administrator URL)
- https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.delete_orphan_files


