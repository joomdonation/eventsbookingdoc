---
title: 'Content - Category'
media_order: content_category.png
routes:
    default: "/frontend-items/article-embedding/content-category"
    aliases:
        - "/plugins/content-category"
taxonomy:
    category: [docs]
---

Use **Content - Events Booking Category** to list the events of a category inside a Joomla article, or another page which runs Joomla content plugins, such as a K2 item. See the [online demo](https://demo.joomdonation.com/eventsbooking/features/other-features/content-category-plugin).

1. Go to **System -> Plugins** and enable **Content - Events Booking Category**.
2. In the content, enter `{ebcategory ID_OF_CATEGORY}`, replacing `ID_OF_CATEGORY` with the category ID. For example:

```
{ebcategory 1}
```

3. Save and view the page on the frontend.

![Content Category Plugin](content_category.png)

Use one category ID per tag, with a single space after `ebcategory`. In a **Custom** module, set **Prepare Content** to **Yes**.

The plugin setting **Fallback Menu Item** chooses the menu item used for event links when no menu item points directly to the event or its main category.
