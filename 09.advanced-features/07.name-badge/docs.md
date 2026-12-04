---
title: 'Name Badge'
published: true
media_order: 'name_badge_settings.png,event_name_badge_settings.png'
---

Create printable name badges for an event, for example to show each attendee's name and organization at a conference. Events Booking fills a badge template with registration data and arranges the badges on sheets for printing from your browser.

## Enable Name Badge

1. Go to **Events Booking -> Configuration -> Badge Settings**.
2. Set **Enable Badge Feature** to **Yes**.
3. Choose your paper and badge sizes, then enter the content in **Badge Template**.
4. Save the configuration.

Start with a short template containing **[FIRST_NAME]**, **[LAST_NAME]**, and **[EVENT_TITLE]**. Add other fields once you have checked the printed size.

### Paper and badge settings

| Setting | How to use it |
| --- | --- |
| **Paper Size** | Choose A4, A6, or Letter in portrait or landscape orientation. Match this choice in your browser's print settings. |
| **Page Margin (mm)** | Space around the badge sheet. The default is 10 mm. Allow enough space for your printer's printable area. |
| **Badge Size Preset** | Choose **Small Badge (90 x 55 mm)**, **ID Card (85 x 54 mm)**, **Conference Badge (105 x 74 mm)**, **Large Badge (148 x 105 mm)**, or **Custom Size**. |
| **Badge Custom Size** | Enter the width and height in millimeters when using **Custom Size**. |
| **Horizontal Gap Between Badges (mm)** and **Vertical Gap Between Badges (mm)** | Space between adjacent badges. Use these to match your badge stock or leave room for cutting. |
| **Cut Guide** | Choose **None**, **Dashed Border**, or **Crop Marks**. |
| **Badge Template** | The content of one badge. Events Booking repeats it for the registrations being exported. |

The number of badges per sheet depends on the paper size, margins, badge dimensions, and gaps. If a badge cannot fit in the usable paper area, Events Booking displays an error; reduce the badge size or margins, or choose larger paper.

<a id="enable-name-badge-for-each-event"></a>

## Customize the template for an event

Open the event and find **Badge Settings**. Enter an event-specific **Badge Template** when that event needs a different design. Otherwise, maintain the shared template in Configuration.

Paper size, margins, badge dimensions, gaps, and cut guides are configured globally. An event-specific template should fit those dimensions.

## Supported tags

Badges use event information and the registration fields available for the event. Useful examples are:

<a id="event-information-tags"></a>

| Tag | Content |
| --- | --- |
| **[FIRST_NAME]**, **[LAST_NAME]** | The registrant's stored name fields. |
| **[ORGANIZATION]** | The Organization field, if it is available for this event and has a value. |
| **[EVENT_TITLE]** | The event title. |
| **[EVENT_DATE]** | The formatted event date and time. |
| **[EVENT_DATE_DATE]**, **[EVENT_DATE_TIME]** | The date or time separately. |
| **[LOCATION_NAME]** | The event's location name. |
| **[TICKET_NUMBER]** | The formatted ticket number, when one has been assigned. |
| **[TICKET_QRCODE]** | A QR code containing the registration's ticket code, for the [built-in or handheld scanner](/advanced-features/check-in-registrants). |

<a id="registration-information"></a>

For another registration field, use its **Name** in uppercase inside brackets. For example, a field named `company` uses **[COMPANY]**. The field must contain data for that attendee. Email-specific placeholders are not a general badge tag reference.

For group registrations, collect member information if you want a different name on each attendee's badge.

<a id="download-name-badge-for-registrants"></a>

## Preview and print badges

1. Go to **Events Booking -> Registrants** and select the event in the event filter. **Export Badges** appears only when an event is selected and the badge feature is enabled globally.
2. To print badges for particular registrants, select their checkboxes. Otherwise, review the active list filters before exporting.
3. Click **Export -> Export Badges**. Events Booking opens a print view.
4. Check the names, template, badge dimensions, and page arrangement, then click **Print Badges**.
5. In the browser's print dialog, select the matching paper size and orientation, use actual size or 100% scale, and disable browser headers and footers. Print a test sheet before using badge stock.

When member information is collected, a selected group billing record expands to its member records, and billing records are excluded from the badges. Without member records, Events Booking uses the registration record's available data; entering a quantity alone does not provide separate attendee names.

The print view uses your browser's printing facilities. If the browser offers **Save as PDF**, you can use that destination to keep a copy of the sheet.

<a id="allow-registrants-to-download-name-badge"></a>

## Distribute badges

Prepare and print badges from the administrator area, then give them to attendees at the event. For documents delivered directly to registrants by email or download link, use [PDF tickets](/advanced-features/tickets-pdf) or [certificates](/advanced-features/certificates).
