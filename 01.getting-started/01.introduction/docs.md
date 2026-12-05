---
title: Introduction
taxonomy:
    category:
        - docs
---

**Events Booking** is an event calendar and registration extension for Joomla. Use it to publish events, collect attendee information, manage registrations, and accept payments. It also supports PDF tickets, QR code check-in, certificates, and name badges. You can display events without accepting registrations.

For example, you can publish a free community meeting, sell places on a training course, or accept individual and group bookings for a conference.

## How the Main Parts Fit Together

| Part | Purpose |
| --- | --- |
| Categories | Organize related events so visitors can browse by topic or event type. |
| Locations | Store venue details that you can reuse for different events. |
| Events | Define what visitors can attend, including dates, prices, capacity, and registration options. |
| Registration custom fields | Choose what information to collect on registration forms, including paid options. These are separate from event custom fields, which describe the event itself. |
| Payment plugins | Configure how registrants pay, using an online gateway or an offline method such as bank transfer. |
| Registrants | Manage registration records, payment status, and attendee information. |
| Menu items and modules | Display event lists, calendars, event details, and registration options on your site. |

A basic setup needs a category, an event, and a way for visitors to access it. Add a location if you need venue details, and configure a payment method if the event requires payment.

## Choose How Visitors Register

Events Booking offers two main registration workflows.

| Workflow | When to use it |
| --- | --- |
| Individual and group registration | Visitors register for one event at a time. Individual registration books one person; group registration books several people and can collect details for each group member. You choose which registration types each event allows. |
| Shopping cart | Visitors select several events and register for them in one checkout. Enable this when booking several events together matters more than using the separate individual and group registration forms. |

The shopping cart replaces the individual and group registration workflow. Choose your workflow before customizing registration forms, because it affects how you collect attendee information. See [Events: Basic Concept](/basic-setup/events/basic-concept) for details.

## Features You Can Add as Needed

Start with a simple event, then follow the linked guides to configure the features your site needs.

| Feature | What you can set up |
| --- | --- |
| Event schedules | Create [recurring events](/basic-setup/events/recurring-events), such as a workshop offered every Monday, with separate bookings for each occurrence. |
| Registration forms | Collect attendee information with [custom fields](/basic-setup/custom-fields). Use [custom fee fields](/basic-setup/custom-fields/custom-fee-fields) to charge for options, such as a $15 lunch or a $30 workshop. |
| Ticket types | Offer Standard, VIP, or Student tickets with different prices and availability using the [Ticket Types plugin](/plugins/ticket-types). |
| Pricing and payments | Configure [payment methods](/basic-setup/payment-plugins), [coupons](/basic-setup/coupons), [tax](/basic-setup/tax-rules), and [deposit payments](/basic-setup/deposit-payment). |
| PDF invoices | Design [invoices](/basic-setup/invoice-integration) with your business details and choose when to generate and email them. |
| Emails and reminders | Customize [emails and messages](/basic-setup/emails-messages), send [email reminders](/basic-setup/auto-reminder), or configure [SMS reminders](/basic-setup/sms-reminder) through an SMS gateway. |
| Waiting lists and cancellations | Offer a [waiting list](/basic-setup/waiting-list) when an event is full and allow [self-service cancellation](/basic-setup/enable-cancel-registration) before a deadline. |
| PDF tickets and check-in | Design and email [PDF tickets](/advanced-features/tickets-pdf), then record attendance using [QR code check-in](/advanced-features/check-in-registrants) with a phone, tablet, or handheld scanner. |
| Certificates | Design [PDF certificates](/advanced-features/certificates) for attendance or course completion. Let eligible registrants download them, or send them from Registrants Management. |
| Name badges | Design and print [name badges](/advanced-features/name-badge) using attendee names, organizations, and other registration details. |
| Registrant management | Manage registration and payment status, import or export attendee data, and email registrants from [Registrants Management](/registrants-management). |
| Frontend management | Allow authorized users to submit and manage events, manage locations, or manage registrants through [frontend pages](/frontend-management). |
| Event display | Choose [event lists and calendars](/frontend-items), display events using [modules](/modules), and translate content for a [multilingual site](/advanced-features/multilingual). |

[Plugins](/plugins) add event content such as speakers, agendas, and sponsors, as well as registration rules and integrations. [Scheduled tasks](/scheduled-tasks) automate reminders and maintenance. Some integrations are available as [paid add-ons](/paid-add-ons).

Some features require enabling an option or a plugin. Integrations may require a separate service account or another Joomla extension; paid add-ons require a separate purchase. Check the relevant feature page for prerequisites and setup instructions.

For a product overview, visit the [Events Booking product page](https://joomdonation.com/joomla-extensions/events-booking-joomla-events-registration.html). To begin setting up your site, check the [Requirements](/getting-started/requirements).
