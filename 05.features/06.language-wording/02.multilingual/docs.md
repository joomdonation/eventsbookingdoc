---
title: Multilingual
media_order: 'translate-language-items.png,translate-category.png,translate-event.png,translate-location.png,translate-field.png,translate-message-item.png'

routes:
    default: "/features/language-wording/multilingual"
    aliases:
        - "/advanced-features/multilingual"
taxonomy:
    category: [docs]
---

On a multilingual Joomla site, you typically create one record per language for an item such as an article. **Events Booking** works differently: you create one category, event, location, or registration field, and enter its translations on that same record. You don't need a duplicate event for each language, so registrations and capacity stay together.

## Before you start

1. Set up your multilingual Joomla site, including the content languages and the **System - Language Filter** plugin.
2. Open the Events Booking administrator area. Events Booking adds the database fields needed for your additional languages.

The **Translation** tabs have one section for each language other than your site's default frontend language. Enter the default language content in the normal fields.

If the tabs do not appear, check that **Disable Multilingual** is not set to **Yes** in **Events Booking -> Configuration**. If your site has many languages, consider **Activate Simple Multilingual**. It creates fewer translation fields; for example, messages and ticket layouts are then not translated for individual events.

## Translate language items

Interface wording, such as labels and buttons, is translated separately from your content. Go to **Events Booking -> Translation**, select the language, and translate the items. See [Translation](/features/language-wording/translation).

![translate-language-items](translate-language-items.png "translate-language-items")

## Translate categories

Go to **Events Booking -> Setup -> Categories**, edit a category, and fill in its **Translation** tab for each language.

![Translate Categories](translate-category.png)

## Translate Events

Edit an event under **Events Booking -> Events** and fill in its **Translation** tab, including the title and descriptions. You can also translate the event's own messages there. To reuse the default language content for a language, check **Use Data From Default Language** on that language's tab.

![translate-event](translate-event.png "translate-event")

## Translate Locations

Go to **Events Booking -> Setup -> Locations**, edit a location, and fill in its **Translation** tab.

![translate-location](translate-location.png "translate-location")

## Translate Custom Fields

Go to **Events Booking -> Setup -> Custom Fields**, edit a field, and fill in its **Translation** tab, such as the title, description, placeholder, and option values. Keep the field's **Name** unchanged.

![translate-field](translate-field.png "translate-field")

## Translate Emails & Messages

Go to **Events Booking -> Setup -> Emails & Messages** and enter your messages on the **Translation** tab for each language.

![translate-message-item](translate-message-item.png "translate-message-item")

## Translate PDF layouts and date formats

The **Translation** tab in **Events Booking -> Configuration** has settings for each language, including date formats, the invoice layout, the [ticket](/features/tickets-attendance-documents/tickets-pdf) layout, and the [certificate](/features/tickets-attendance-documents/certificates) layout.

A layout entered on an event takes priority over these shared layouts. You can translate an event's ticket layout on the event's **Translation** tab, but an event's certificate layout is used for all languages.

## Check each language

Switch the frontend language and check an event list, an event details page, the registration form, the completion message, and a test registration email. If you use PDF tickets or certificates, check their text and fonts too.

If you get a database error about a missing field after adding a language, back up your database and use [Tools -> Fix Database Schema](/tools). If you get a **Row size too large** error because your site has many languages, follow the instructions on the same page.
