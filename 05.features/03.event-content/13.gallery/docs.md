---
title: Gallery
media_order: 'gallery_fontend.png,gallery.png'
visible: true
routes:
    default: "/features/event-content/gallery"
    aliases:
        - "/plugins/gallery"
taxonomy:
    category: [docs]
---

Use **Events Booking - Gallery** to add an image gallery to the event details page, for example photos of the venue or of a previous event. See the **Gallery** section of the [online demo](https://demo.joomdonation.com/eventsbooking/features/advanced-features/gallery-plugin).

## Add Images

1. Go to **System -> Plugins** and enable **Events Booking - Gallery**.
2. Add or edit an event and open the **Gallery** tab.
3. Add a row for each picture, choose the **Image**, and optionally enter a **Title**.
4. Save the event.

![Add images gallery for event](gallery.png)

The event page displays thumbnails. Visitors can click one to view the larger image and browse the others.

![Gallery on event details page](gallery_fontend.png)

## Plugin Settings

- **Thumb Width** and **Thumb Height:** size of the generated thumbnails. Default: **150** each.
- **Output Position:** **Before register buttons** (default) or **After register buttons**.
- **Show On Frontend:** show the tab on the frontend event submission form. Default: **No**.

Child events (recurring or [additional dates](/basic-setup/events/additional-dates)) display the gallery of their parent event, and do not have their own **Gallery** tab.
