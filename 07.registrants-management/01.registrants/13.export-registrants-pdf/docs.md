---
title: 'Export Registrants PDF'
published: true
media_order: registrants-export-pdf.png
routes:
    default: "/registrants-management/export-registrants-pdf"
taxonomy:
    category: [docs]
---

Click **Export -> Export (PDF)** in the toolbar to create a PDF list of registrants. As with [Export Registrants](/registrants-management/export-registrants), you can select individual records, or filter the list (for example by event or status) before exporting. The group record settings on the **Export Registrants Settings** tab apply here too.

![registrants-export-pdf](registrants-export-pdf.png "registrants-export-pdf")

## Customize the PDF Layout

Because of the limited page width, the PDF only contains basic fields. To change it, create a layout override:

1. Copy **components/com_eventbooking/themes/default/common/registrants_pdf.php** to **templates/YOUR_TEMPLATE/html/com_eventbooking/common/registrants_pdf.php**, where YOUR_TEMPLATE is your site template.
2. Modify the copied file.

The override is not lost when you update Events Booking, and it is also used by frontend registrants management. If you want a different layout in the administrator area only, put another copy in **administrator/templates/YOUR_ADMIN_TEMPLATE/html/com_eventbooking/common** (the default administrator template is **atum**).
