---
title: 'Export Registrants'
media_order: 'export_while_viewing_events.png,frontend-export-registrants.png,export-registrants-inside-event.png'
---

Authorized users can export registrants to an Excel file from the frontend. The available records depend on both permission and event ownership, including **Only Show Registrants Of Events Owner** in Configuration.

1. On the [Registrants Management](/frontend-management/manage-registrants) page, users with **Front-end Registrants Management** permission can export the records available to them. When the owner-only setting is enabled, ordinary managers are restricted to their own events; disabling it permits management across events. Select an event or apply filters as when [exporting registrants from the administrator area](/registrants-management/export-registrants).

![frontend-export-registrants](frontend-export-registrants.png "frontend-export-registrants")

2. An event's creator can use **Export Registrants** on that event's list entry or details page. With the owner-only setting disabled, users with registrant-management permission can also export another user's event. With it enabled, ordinary managers must own that specific event to use its export button.

![export-registrants-inside-event](export-registrants-inside-event.png "export-registrants-inside-event")

3. Create an Events Booking menu item of type **Export Registrants** for a direct download. Choose an **Event** to export that event, or leave it unrestricted to export the records the user is allowed to access. An unrestricted export requires [registrant-management permission](/frontend-management/manage-registrants#permission-configuration); it does not bypass the owner-only setting.

The same export-column and group-record settings apply as in the administrator area. Test the download with the intended organizer's account, including an event owned by someone else, before relying on a frontend export menu item.
