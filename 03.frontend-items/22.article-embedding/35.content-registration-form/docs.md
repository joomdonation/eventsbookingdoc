---
title: 'Content - Registration Form'
media_order: content_registration_form.png
routes:
    default: "/frontend-items/article-embedding/content-registration-form"
    aliases:
        - "/plugins/content-registration-form"
taxonomy:
    category: [docs]
---

Use **Content - Events Booking Registration Form** to place an event's **individual** registration form inside a Joomla article, or another page which runs Joomla content plugins, such as a K2 item. See the [online demo](https://demo.joomdonation.com/eventsbooking/features/other-features/content-registration-form).

1. Go to **System -> Plugins** and enable **Content - Events Booking Registration Form**.
2. In the content, enter `{ebregister ID_OF_EVENT}`, replacing `ID_OF_EVENT` with the event ID. For example:

```
{ebregister 1}
```

3. Save and view the page on the frontend.

![Content Registration Form](content_registration_form.png)

Nothing is shown if the event does not exist or is unpublished. The tag does not provide a group registration form. In the administrator area you can also enable the **Button - Individual Registration Form** editor plugin and use the **EB Register** button.

Submit a test registration from the page, and check how it behaves for an event which is full or closed.
