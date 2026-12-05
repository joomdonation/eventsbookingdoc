---
title: 'Registration History'

media_order: 'registration-history.png,registration_history_parameters.png'
taxonomy:
    category: [docs]
---

If registrants have accounts on your site, create an Events Booking menu item of type **Registration History**. Once they log in, registrants can open it to view their event registrations, make outstanding payments, and download documents such as invoices. Guests are asked to log in first.

![Registration History](registration-history.png)

## Which Registrations Are Listed

The page lists registrations made by the logged-in user, and registrations made without logging in using the same email address. Pending registrations with an online payment method, where the payment was not completed, are not listed.

Whether group billing and group member records appear follows the **Include Group Billing Records In Registrants Management** and **Include Group Members Records In Registrants Management** settings.

## Menu Settings

| Setting | Purpose |
| --- | --- |
| **Categories** | Show only registrations for events whose main category is selected here. |
| **Show Registrations Of Past Events** | Set to **No** to list only registrations for events which haven't ended. |
| **Show Cancelled Registrations** | Show or hide cancelled registrations. |
| **Show Invoice Column** | Show or hide invoice download links. |
| **Show Ticket Column** | Show or hide ticket download links. |
| **Show Certificate Column** | Show or hide certificate download links. |
| **Number Records** | Number of registrations per page. |
| **Intro Text** | Text at the top of the page. |

## What Registrants Can Do

Registrants can search the list, filter it by event, sort it by its columns, and click their name to view a registration. Depending on the registration and your settings, they also see:

- **Make Payment**, to pay a pending offline payment registration or a remaining balance online, or to pay for a waiting list registration when places are available and payment for waiting list registrations is enabled.
- **Cancel Registration**, if [cancellation](/features/registration-options/customer-cancellation) is enabled for the event and still allowed.
- **Invoice** downloads, if invoices are enabled and one has been generated.
- **Ticket** downloads for paid registrations with a [ticket](/features/tickets-attendance-documents/tickets-pdf).
- **Certificate** downloads for paid registrations after the event has ended, if [certificates](/features/tickets-attendance-documents/certificates) are enabled. You can require that the registrant was checked in.

## Customize Registration History

Go to **Events Booking -> Configuration**, open the **Themes** tab, and find the **Registration History** section.

- **Order By** and **Order Direction** change the default order of the records.
- Further options show or hide columns: **Show Number Registrants**, **Show Amount**, **Show Registration Date**, **Show Registration Status**, and **Show Transaction ID**.
- To add a column for a custom field, edit the field and set **Show On Registration History** to **Yes**. The first name and last name columns are controlled the same way.

![registration_history_parameters](registration_history_parameters.png "Registration History Parameters")

For further customization, copy **components/com_eventbooking/themes/default/history/default.php** to **templates/YOUR_TEMPLATE/html/com_eventbooking/history/default.php** and edit the copy, so extension updates preserve your changes.
