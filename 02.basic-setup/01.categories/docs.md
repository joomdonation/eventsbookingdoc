---
title: Categories
media_order: 'categories.png,new_category.png'
taxonomy:
    category:
        - docs
process:
    markdown: true
    twig: true
---

Categories group related events, such as **Conferences**, **Workshops**, and **Training Courses**, and can contain subcategories.

Go to **Events Booking -> Setup -> Categories** to manage parent and child categories. From this list, you can search, filter, sort, publish, unpublish, and delete categories.

![Categories navigation and event counts](categories.png?crop=20,80,1570,454)

## How Events Use Categories

Base categories on how visitors browse your events, such as by topic or type. Use [locations](/basic-setup/locations) for venues.

Each event has one main **Category** and can have **Additional Categories**:

- The **main category** supplies the [category defaults](#category-defaults-and-pre) and the event's colors on the calendar.
- **Additional categories** list the same event in more places, with one capacity and one set of registrations.

A subcategory does not inherit settings from its parent. Defaults always come from the event's main category.

If **Additional Categories** is hidden in the event form, enable **Show Additional Categories**; see [Customize Event Form](/basic-setup/events/customize-event-form).

## Add or Edit a Category

Click **New** to create a category, or select a category name to edit it. The main settings are explained below.

![Category form tabs and main settings](new_category.png?crop=39,110,1754,445)

[View the full category form](new_category.png).

Start with the category's name and content, then adjust its display and access settings as needed.

| Setting | Guidance |
| --- | --- |
| **Name** | Required. Choose a name that helps visitors identify the events in this category. |
| **Parent** | Select a parent for a subcategory, or **- No Parent -** for a top-level category. |
| **Image** | Optional category illustration, displayed where supported by the frontend layout. |
| **Description** | Optional introduction to the category, displayed where supported by the frontend layout. |
| **Layout** | Choose how events appear when visitors follow a category link. A **Category** menu item's layout takes precedence over this choice. |
| **Custom Detail URL** | Send visitors to a category page built elsewhere, such as with a page builder. Otherwise, leave it blank. |
| **Text Color** and **Background Color** | Give events in this main category a distinct appearance on the calendar. |
| **Access Level** | Limit access to the category page and its appearance in lists. To restrict the events themselves, set their own **Access Level**. |
| **Submit Event Access Level** | Limit who can select this category when submitting events from the frontend. They also need permission to submit events. |

See the [full settings reference](#full-settings-reference) below for all fields on the **General** and **Metadata** tabs.

## Category Defaults and Precedence

Use **Payment Methods**, **PayPal Email**, **Notification Emails**, **Tax Rate**, and the **Messages** tab only when events in this category need different settings from the rest of the site. Otherwise, leave these optional settings unchanged.

For payment settings, notification recipients, and messages, the priority is **Event -> Main Category -> Global**: an event's value takes priority; when it is empty, the main category's value is used, followed by the global setting or payment plugin default. Parent and additional categories do not supply these defaults.

**Tax Rate** applies only when **Activate Simple Tax** is enabled. A positive event rate takes priority; an event rate of **0** uses the category rate. If both rates are **0**, no simple tax is charged. See [Tax](/basic-setup/tax-rules).

Use the **Messages** tab to customize selected registration messages and emails for the category. Leave fields empty to keep the defaults. See [Emails & Messages](/basic-setup/emails-messages) for message purposes and supported tags. Reminder content does not enable or schedule reminders; see [Setup Reminder](/basic-setup/auto-reminder).

## Unpublishing and Deletion

Unpublishing a category makes its category page unavailable and removes it from category lists and from category selection in the event form. Its events and subcategories keep their own publication status.

Deleting a category does not delete or reassign its events or subcategories. Events that keep the deleted category as their main category no longer appear on the calendar. Before deleting, use the **Number Events** column to open the category's events and assign them a new main category. Move subcategories to another parent.

## Common Issues

| Symptom | What to check |
| --- | --- |
| A parent category page does not show events assigned to its subcategories | Enable **Show Events From All Children Categories** in **Configuration -> Themes**. This is off by default. |
| A category is missing from category lists | Check **Published**, **Access Level**, and that **Parent** matches the level the list displays. On multilingual sites, also check **Language** and the translated **Name** for the visitor's language. Check category inclusions and exclusions in the menu item or module. |
| Events disappeared from the calendar after their main category was deleted | Assign those events a new main category; see [Unpublishing and Deletion](#unpublishing-and-deletion). |

## Full Settings Reference

Use these tables to look up individual fields. Optional override behavior is explained under [Category Defaults and Precedence](#category-defaults-and-pre).

### General

| Field | Description |
| ------ | ----------- |
| Name | The category name shown to visitors. Required. |
| Alias | Used in the category's SEF URLs. Generated from **Name** when left blank. |
| Parent | Select a parent to create a subcategory, or **- No Parent -** for a top-level category. |
| Layout | Event listing layout: **Default Layout**, **Table Layout**, **Timeline Layout**, **Columns Layout**, **Grid Layout**, or **List Layout**. See [Add or Edit a Category](#add-or-edit-a-category) for menu item precedence. |
| Image | The category image, shown where the frontend layout displays it. |
| Image ALT Text | Alternative text for the category image. |
| Custom Detail URL | Replaces the link to the category page in category lists and the calendar legend. Leave blank unless the category page is built elsewhere, such as with a page builder. |
| Description | The category description, shown where the frontend layout displays it. |
| Tax Rate | Simple tax percentage, such as **10** for 10%. Shown only when **Activate Simple Tax** is enabled. See [Category Defaults and Precedence](#category-defaults-and-pre). |
| Payment Methods | Payment methods offered for the category's events when the event selects none. **All Payment Methods** (the default) allows all published methods available to the visitor's access levels. |
| PayPal Email | PayPal account that receives payments for the category's events when the event has no PayPal email. When both are empty, the **PayPal** payment plugin's account is used. |
| Notification Emails | Comma-separated addresses that receive registration notifications for the category's events when the event has none. Replaces, rather than adds to, the global **Notification Emails** recipients. When both event and category values are empty, the global setting is used. |
| Text Color | Text color of the category's events on the calendar. |
| Background Color | Background color of the category's events on the calendar and in the calendar legend. |
| Access Level | Category visibility; see [Add or Edit a Category](#add-or-edit-a-category) for the distinction between category and event access. |
| Submit Event Access Level | Who can choose this category when submitting events from the frontend. Users also need permission to submit events. |
| Language | Category lists show the category only to visitors browsing in this language, or in every language when set to **All**. Shown only on multilingual sites. To show one category in several languages, keep **All** and translate it on the **Translation** tab; see [Multilingual](/advanced-features/multilingual). |
| Published | Only published categories can be selected for events or opened on the frontend. |

### Metadata

| Field | Description |
| ------ | ----------- |
| Browser Page Title | Title of the category page in the browser tab. Uses the default page title when blank. |
| Page Heading | Heading of the category page. When blank, the menu item's heading or the category name is used. |
| Meta Description | Meta description of the category page. |
| Keywords | Meta keywords of the category page. |
| Robots | Robots instruction for the category page: **Use Global** (the default), **index, follow**, **noindex, follow**, **index, nofollow**, or **noindex, nofollow**. |

### Messages

This tab contains category overrides for registration form messages, registration emails, thank-you messages, approval emails, and reminder subjects and bodies. See [Category Defaults and Precedence](#category-defaults-and-pre) and [Emails & Messages](/basic-setup/emails-messages). Fourth to sixth reminder fields appear after they are added with the [Tools](/tools) page.
