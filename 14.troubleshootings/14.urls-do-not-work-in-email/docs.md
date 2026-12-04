---
title: 'URLs do not work in email'
media_order: tiny-mce-parameters.png
---

Links sent by email need an absolute website address. If a link works on the site but fails from an inbox, inspect the actual URL in the received message and the saved message layout.

1. Edit the message under **Events Booking -> Emails & Messages** and check that manually entered website links include the full address, such as `https://example.com/events`.
2. If the editor changes the link when saving, review its URL settings under **System -> Plugins**. For TinyMCE or another editor with this option, use absolute URLs for email content and save the message again.
3. Send a new test message and open the link from the inbox. Check that the target is published and accessible to the recipient.

![TinyMCE URL settings example](tiny-mce-parameters.png)

The screenshot is an example of an editor's settings; labels and available options depend on the editor/version. Events Booking also converts relative URLs during normal email processing, so persistent problems may involve an incorrectly saved URL, a custom email layout or the destination's access rules.
