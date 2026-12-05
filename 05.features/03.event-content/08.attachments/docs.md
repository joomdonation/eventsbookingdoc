---
title: Attachments
media_order: event-attachments.png
routes:
    default: "/features/event-content/attachments"
    aliases:
        - "/plugins/attachments"
taxonomy:
    category: [docs]
---

By default, an event form lets you attach files in its attachment field. Enable **Events Booking - Attachments** when you want a dedicated place to upload several new files and reuse files which are already on the server.

## Add Attachments

1. Go to **System -> Plugins** and enable **Events Booking - Attachments**.
2. Add or edit an event and open the **Event Attachments** tab.
3. Choose files in **Select Existing Attachments**, and/or add rows and upload new files.
4. Save the event. Files with an extension which is not allowed are not uploaded.

![event-attachments](event-attachments.png "event-attachments")

Allowed extensions are set in **Attachment File Types** under **Events Booking -> Configuration -> General**. Uploading a file with the same name as an existing attachment can affect other events which use it, so give files distinct names.

## Where Attachments Appear

Configure these options under **Events Booking -> Configuration -> Themes**:

- **Show Attachment In Frontend:** display download links in event lists and on event pages.
- **Send Event Attachments:** control whether the files are attached to registration emails. The choices are **No**, **Yes**, and **Only To Paid Registrants**. If files should only reach people who have paid, send a test registration with a pending payment to confirm the result.
- **Show Attachments From Parent Event:** show the parent's files on child events which have none.

The plugin setting **Show On Frontend** (default **No**) adds the tab to the frontend event submission form.
