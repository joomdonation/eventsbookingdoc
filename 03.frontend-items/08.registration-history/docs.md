---
title: 'Registration History'
taxonomy:
    category:
        - docs
media_order: 'registration-history.png,registration_history_parameters.png'
---

Registration History gives logged-in customers access to their bookings and available documents. Use it as a customer account page; staff management belongs under [Frontend Management](/frontend-management/manage-registrants).

## Create the Page

1. Create an **Events Booking -> Registration History** menu item.
2. Set its Joomla **Access** to **Registered** if it should be visible only to account holders.
3. Review its Options, save, and open it with an ordinary customer account that has a booking.

![Registration History](registration-history.png)

The page requires login. It finds bookings linked to the account, and can also include guest bookings with no linked account whose email matches the logged-in user's email. It does not show every registration on the site.

## Menu Item Options

| Setting | Purpose |
| --- | --- |
| **Categories** | Restrict bookings by the event's main category. Leave empty for no category restriction. |
| **Show Registrations Of Past Events** | Include or hide bookings for past events. |
| **Show Cancelled Registrations** | Include or hide cancelled registrations. |
| **Show Invoice Column** | Offer the invoice column when invoicing is enabled. |
| **Show Ticket Column** / **Show Certificate Column** | Offer document columns when eligible documents are available. |
| **Number Records** | Set the page size. |
| **Intro Text** | Introduce the account page. |

A column setting does not enable document generation or make every registration eligible. See [Invoicing](/basic-setup/invoice-integration), [PDF Tickets](/advanced-features/tickets-pdf), and [Certificates](/advanced-features/certificates) for their setup and conditions.

Pending online bookings are excluded while they remain Pending. If a customer cannot find a booking, check the registration's account/email association, status, main category, and the menu's past/cancelled filters.

<a id="customize-registration-history"></a>

## Customize the Display

Go to **Events Booking -> Configuration -> Themes -> Registration History** to adjust the record order and displayed columns, such as number of registrants, amount, registration date, registration status, and transaction ID.

For registration fields, review **Show On Registration History** under **Custom Fields**. Check group billing/member display settings when attendees are collected.

![Registration History Parameters](registration_history_parameters.png)

For an HTML change, copy the required layout into your template override before editing it. The default starting file is `components/com_eventbooking/themes/default/history/default.php`, with the copy at `templates/YOUR_TEMPLATE/html/com_eventbooking/history/default.php`. Follow [Customize Layouts](/developer-documentation/customize-layout) and test the override after extension updates.

## Check Customer Actions

Eligible bookings can offer cancellation, remaining-balance payment, and document downloads. These actions depend on the booking and feature settings; displaying the history page does not enable them automatically. See [Cancellation](/basic-setup/enable-cancel-registration) and [Deposit Payment](/basic-setup/deposit-payment).

Test a free booking, a paid booking, a deposit, and a group booking where offered. Check links and downloaded documents with the customer account. A free approved booking can display **Paid** even though no money was collected.
