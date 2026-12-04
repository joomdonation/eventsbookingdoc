---
title: Multilingual
media_order: 'translate-language-items.png,translate-category.png,translate-event.png,translate-location.png,translate-field.png,translate-message-item.png'
taxonomy:
    category:
        - docs
---

**Events Booking** stores translations with the same category, event, location, or registration field. You do not need a duplicate event merely to display its title and description in another language. Open the record's **Translation** tab to enter the other languages.

First configure the languages used by your Joomla site. Translation tabs depend on Joomla multilingual mode and the available additional languages. Translating interface wording is separate from translating the event content and messages described below.

## Translate language items

Go to **Events Booking -> Translation**, select a language, and translate the interface labels and messages used by the extension. See [Translation](/basic-setup/Translation) for the distinction between interface wording and content.

![translate-language-items](translate-language-items.png "translate-language-items")

## Translate categories

Open **Events Booking -> Setup -> Categories**, edit a category, and enter its translations on the **Translation** tab. Translate each additional language used by your site.
![Translate Categories](translate-category.png)

## Translate Events

Open **Events Booking -> Events**, edit an event, and enter its translated title, descriptions, and other available text on the **Translation** tab.

![translate-event](translate-event.png "translate-event")

## Translate Locations
Open **Events Booking -> Setup -> Locations**, edit a location, and enter its translated information on the **Translation** tab.

![translate-location](translate-location.png "translate-location")

## Translate Custom Fields

Open **Events Booking -> Setup -> Custom Fields**, edit a registration field, and translate its label and other available text on the **Translation** tab. Keep the field's internal **Name** unchanged; translations belong to the same field.

![translate-field](translate-field.png "translate-field")

## Translate Emails & Messages
Open **Events Booking -> Emails & Messages**, edit each message your site uses, and enter the additional-language versions. Check event-specific message overrides as well; translating a shared message does not translate separately entered event text.

![translate-message-item](translate-message-item.png "translate-message-item")

If a missing database field causes an SQL error after adding languages, back up the database and use **Tools -> Fix Database Schema**. See [Tools](/tools).

## Check each language

Switch the frontend language and check an event list, event details, registration fields, completion message, and a test registration email. If you use PDF tickets or certificates, inspect their text and font in each language too. Review both shared defaults and event-specific text when a translation is missing.