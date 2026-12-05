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

Categories group events so visitors can browse related events, for example **Conferences**, **Workshops**, and **Training Courses**. They can be nested to any depth. A category can also provide default payment, notification, tax, and message settings for its events.

Events Booking has its own categories, managed at **Events Booking -> Setup -> Categories**. Joomla's content categories are not used.

![Categories](categories.png)

## How Events Use Categories

Base categories on how visitors browse your events, such as by topic or type. Use [locations](/basic-setup/locations) for venues.

Each event has one main **Category** and can have **Additional Categories**:

- The **main category** supplies the category defaults described in the next section and the event's colors on the calendar.
- **Additional categories** only list the event in more places. It remains one event with one capacity and one set of registrations. For example, a Joomla workshop can have **Beginner Workshops** as its main category and also appear under **Web Development**.

A subcategory does not inherit settings from its parent. Defaults always come from the event's main category.

The **Additional Categories** field appears in the event form when **Show Additional Categories** is set to **Yes** in **Events Booking -> Configuration -> Backend Submit Event Form**, which is the default. See [Customize Event Form](/basic-setup/events/customize-event-form).

## Category Defaults and Precedence

**Payment Methods**, **PayPal Email**, **Notification Emails**, **Tax Rate**, and the **Messages** tab provide defaults for events whose main category is this category. Event settings generally take precedence over main-category settings. The tables below explain each setting's fallback and any exceptions. Leave these fields empty unless the category needs different values from the rest of the site.

For example, set **Notification Emails** to **training@example.com** on a **Training** category so the department receives registration notifications. Override it on an individual event only when another team should be notified.

## Category Settings

Click **New** to create a category, or click a category's name to edit it.

![Add New Category](new_category.png)

### General

| Field | Description |
| ------ | ----------- |
| Name | The category name shown to visitors. Required. |
| Alias | Used in the category's SEF URLs. Generated from **Name** when left blank. |
| Parent | Select a parent to create a subcategory, or **- No Parent -** for a top-level category. |
| Layout | How the category page lists its events: **Default Layout**, **Table Layout**, **Timeline Layout**, **Columns Layout**, **Grid Layout**, or **List Layout**. A **Category** menu item's layout takes precedence; see [Display Behavior](#display-behavior). |
| Image | The category image, shown where the frontend layout displays it. |
| Image ALT Text | Alternative text for the category image. |
| Custom Detail URL | Replaces the link to the category page in category lists and the calendar legend. Leave blank unless the category page is built elsewhere, such as with a page builder. |
| Description | The category description, shown where the frontend layout displays it. |
| Tax Rate | Tax percentage for the category's events, such as **10** for 10%. Shown only when **Activate Simple Tax** is set to **Yes** in Configuration. An event uses its own rate when it is greater than 0. When both are empty, no tax is charged. See [Tax](/basic-setup/tax-rules). |
| Payment Methods | Payment methods offered for the category's events when the event selects none. **All Payment Methods** (the default) offers every published payment method. |
| PayPal Email | PayPal account that receives payments for the category's events when the event has no PayPal email. When both are empty, the **PayPal** payment plugin's account is used. |
| Notification Emails | Comma-separated addresses that receive registration notifications for the category's events when the event has none. When both are empty, the global **Notification Emails** setting is used. |
| Text Color | Text color of the category's events on the calendar. |
| Background Color | Background color of the category's events on the calendar and in the calendar legend. |
| Access Level | Who can open the category page and see the category in lists and filters. It does not restrict the category's events; see [Visibility, Unpublishing, and Deletion](#visibility-unpublishing-and-deletion). |
| Submit Event Access Level | Who can choose this category when submitting events from the frontend. Users also need permission to submit events. |
| Language | The category's language. Shown only on multilingual sites. |
| Published | Only published categories can be selected for events or opened on the frontend. |

### Custom Fields Tab

A tab for category custom fields appears when category custom fields have been configured. Its fields depend on that configuration.

### Metadata

| Field | Description |
| ------ | ----------- |
| Browser Page Title | Title of the category page in the browser tab. Uses the default page title when blank. |
| Page Heading | Heading of the category page. When blank, the menu item's heading or the category name is used. |
| Meta Description | Meta description of the category page. |
| Keywords | Meta keywords of the category page. |
| Robots | Robots instruction for the category page: **Use Global** (the default), **index, follow**, **noindex, follow**, **index, nofollow**, or **noindex, nofollow**. |

### Messages

Each message overrides its global version in **Events Booking -> Setup -> Emails & Messages** for the category's events, following [Category Defaults and Precedence](#category-defaults-and-precedence). Leave a field empty to use the global message. Each field supports the same tags as its global version; see [Emails & Messages](/basic-setup/emails-messages).

| Field | Description |
| ------ | ----------- |
| Registration Form Message (Individual) | Shown above the individual registration form. |
| Registration Form Message (Group) | Shown above the group registration form. |
| Admin Email Body | Registration notification email sent to administrators. |
| User Email Subject | Subject of the registration confirmation email sent to the registrant. |
| User Email Body | Body of the registration confirmation email. |
| User Email Body (Offline Payment) | Confirmation email body used when the registrant chooses an offline payment method. |
| Group Member Email Body | Email sent to each group member when group member emails are enabled. |
| Thank You Message | Shown after registration is completed. |
| Thank You Message (Offline) | Shown after registration with an offline payment method. |
| Registration Approved Email Body | Email sent when a registration is approved. |
| First, Second, and Third Reminder Email Subject and Body | Content of the reminder emails. Editing them does not enable or schedule reminders; see [Setup Reminder](/basic-setup/auto-reminder). Fourth to sixth reminder fields appear after they are added with the [Tools](/tools) page. |

### Category Custom Settings

This tab appears when a custom settings layout has been added. Its fields depend on that customization.

### Translation

Shown on multilingual sites, with a tab for each additional content language.

| Field | Description |
| ------ | ----------- |
| Name, Alias, Custom Detail URL, Description | Translations of the matching **General** fields. |
| Browser Page Title, Page Heading, Keywords, Meta Description | Translations of the matching **Metadata** fields. |
| Message fields | Translations of the registration form messages, email bodies, thank you messages, and approval email. Shown only when **Activate Simple Multilingual** is set to **No** in Configuration. |

See [Multilingual](/advanced-features/multilingual) for the full setup.

## Display Behavior

The category's **Layout** applies when visitors reach the category page from category lists or event links. When the page is displayed through a Joomla menu item of a **Category** type, the menu item's layout is used instead.

Events use the **Text Color** and **Background Color** of their main category on the calendar.

The ordering in the Categories list applies where the frontend sorts categories by ordering. Menu items, modules, and category dropdowns can use their own sorting settings.

## Visibility, Unpublishing, and Deletion

A category's **Access Level** controls only the category page and the category's appearance in lists and filters. Each event follows its own **Access Level** and can still appear in other listings, such as the calendar.

Unpublishing a category makes its category page unavailable and removes it from category lists and from category selection in the event form. Its events and subcategories keep their own publication status.

Deleting a category does not delete or reassign its events or subcategories. Events that keep the deleted category as their main category no longer appear on the calendar. Before deleting, use the **Number Events** column to open the category's events and assign them a new main category. Move subcategories to another parent.

If a category does not appear on the frontend, check **Published**, **Access Level**, **Language** on multilingual sites, and any category restrictions in the menu item or module. Publishing a category does not create a Joomla menu item.
