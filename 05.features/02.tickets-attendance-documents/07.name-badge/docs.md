---
title: 'Name Badge'
published: true
media_order: 'name_badge_settings.png,event_name_badge_settings.png'
routes:
    default: "/features/tickets-attendance-documents/name-badge"
    aliases:
        - "/advanced-features/name-badge"
taxonomy:
    category: [docs]
---

Create printable name badges, for example to show each attendee's name and organization at a conference. Events Booking fills a badge template with registration data and arranges the badges on sheets, which you print from your browser.

## Enable Name Badge

1. Go to **Events Booking -> Configuration** and open the **Badge Settings** tab.
2. Set **Enable Badge Feature** to **Yes**.
3. Choose your paper and badge sizes, and enter your design in **Badge Template**.
4. Click **Save**.

| Setting | Purpose |
| --- | --- |
| **Paper Size** | A4, A6, or Letter, portrait or landscape. |
| **Page Margin (mm)** | Margin around the sheet. The default is **10**. |
| **Badge Size Preset** | **Small Badge (90 x 55 mm)**, **ID Card (85 x 54 mm)**, **Conference Badge (105 x 74 mm)** (the default), **Large Badge (148 x 105 mm)**, or **Custom**. |
| **Badge Custom Size** | Width and height in millimeters, used with **Custom**. |
| **Horizontal Gap Between Badges (mm)** and **Vertical Gap Between Badges (mm)** | Space between badges, for example to match perforated badge stock. |
| **Cut Guide** | **None**, **Dashed Border**, or **Crop Marks**. |
| **Badge Template** | The content of one badge. |

The number of badges on each sheet depends on these sizes. For example, A4 portrait with a 10 mm margin and no gaps holds three Conference Badges, one per row. If a badge cannot fit on the paper, you see an error when exporting; reduce the badge size or margin, or choose larger paper.

<a id="enable-name-badge-for-each-event"></a>

## Customize the template for an event

To give one event a different design, edit it, open the **Badge Settings** tab, and enter its **Badge Template**. Leave the template empty to use the one from Configuration. You don't need to change **Enable Badge Feature** on this tab in order to export badges.

Paper size, margin, badge size, gaps, and cut guide always come from Configuration.

<a id="supported-tags"></a>

## Supported tags

<a id="event-information-tags"></a>
<a id="registration-information"></a>

| Tag | Content |
| --- | --- |
| **[FIRST_NAME]**, **[LAST_NAME]** | The attendee's name. |
| **[ORGANIZATION]** | The attendee's organization. |
| **[EVENT_TITLE]** | The event title. |
| **[EVENT_DATE]**, **[EVENT_DATE_DATE]**, **[EVENT_DATE_TIME]** | The event date and time, together or separately. |
| **[LOCATION_NAME]** | The location name. |
| **[TICKET_NUMBER]** | The [ticket](/features/tickets-attendance-documents/tickets-pdf) number, if one has been issued. |
| **[TICKET_QRCODE]** | QR code for the [built-in or handheld check-in scanner](/features/tickets-attendance-documents/check-in-registrants). |

For another registration field, use its **Name** in uppercase inside brackets; a field named `job_title` uses **[JOB_TITLE]**. If a registrant has no value for a custom field, the tag itself can remain on the badge, so check the preview before printing. The badge template supports fewer tags than emails and tickets; for example, use **[FIRST_NAME] [LAST_NAME]** rather than **[NAME]**.

<a id="download-name-badge-for-registrants"></a>

## Preview and print badges

1. Go to **Events Booking -> Registrants** and select an event in the event filter. **Export Badges** appears only when an event is selected and the badge feature is enabled.
2. Select the checkboxes of the registrations you want badges for. To print badges for the whole event, filter the list to the registrants you want, for example **Paid** ones, show all of them on one page, and check the box in the table header.
3. Click **Export -> Export Badges**. A print preview opens.
4. Check the badges, then click **Print Badges**.
5. In your browser's print dialog, select the same paper size and orientation, print at actual size (100%), and turn off headers and footers. Print a test sheet before using badge stock.

Always select the registrations first. The filters on the Registrants screen do not limit the export when nothing is selected, so you could get badges for cancelled or unpaid registrations.

When member information is collected, selecting a group billing record prints badges for its members, and the billing record itself gets no badge. Without member information, a group gets only the badge of its billing record.

<a id="allow-registrants-to-download-name-badge"></a>

## Distribute badges

Badges are printed from Registrants Management; there is no badge download link to send to registrants. To send attendees a document they can download themselves, use [PDF tickets](/features/tickets-attendance-documents/tickets-pdf) or [certificates](/features/tickets-attendance-documents/certificates).
