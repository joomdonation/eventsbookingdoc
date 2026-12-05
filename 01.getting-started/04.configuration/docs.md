---
title: Configuration
media_order: 'configuration.png,configuration-tabs.png'
taxonomy:
    category: [docs]
---

Events Booking creates a default configuration during installation. Start with the template framework, currency, registration workflow, and email settings, then configure additional features as you need them.

Open **Events Booking -> Configuration**. Most settings below are on the **General** tab; other tabs are identified where needed. Field help explains individual options.

This page covers the main setup decisions rather than every configuration option. Review tax, attendee information, and documents according to the events you offer.

## Template Frontend Framework

Set **Template Frontend Framework** to match your site template so Events Booking uses the appropriate styles for buttons, forms, and layouts.

| Your template's framework | Template Frontend Framework |
| --- | --- |
| Bootstrap 5 | **Bootstrap 5** |
| Bootstrap 4 | **Bootstrap 4** |
| Bootstrap 3 | **Bootstrap 3** |
| UIkit 3, including applicable YOOtheme templates | **UIKIT3** |

The default is **Bootstrap 5**. If you do not know which framework your template uses, check its documentation or ask its provider.

When your template already loads Bootstrap, leave **Load Bootstrap CSS** set to **No** to avoid loading it twice. If you select Bootstrap 5 and your template does not load Bootstrap CSS, enable this option. For a UIkit template, select **UIKIT3**; loading Bootstrap CSS is not a substitute for choosing the matching framework.

After saving, open an event list and a registration form on the frontend. Check the layout and controls on desktop and mobile.

## Date Time Format

Review the following settings in the **Date & Time Format** section.

| Setting | What it controls |
| --- | --- |
| **Date Format** | Date-only display, including registration dates and event dates without a time. |
| **Event Date Format** | Display of event dates and times, including event start and end dates. |
| **Event Time Format** | Time-only display, including calendar entries and the end time of a same-day event. |
| **Date Picker Format** | The selectable date format for date pickers, including event dates and date custom fields. |

For the first three settings, use [PHP date and time format characters](https://www.php.net/manual/en/datetime.format.php). For example, `d-m-Y H:i` displays **03-12-2026 14:30**, while `d-m-Y g:i a` displays **03-12-2026 2:30 pm**. Choose **Date Picker Format** from its available options separately.

To switch to a 24-hour clock, use `H:i` for the time portion of **Event Date Format** and for **Event Time Format**. The **Full Calendar** menu item has its own **Event Time Format** parameter, which uses a different format syntax; see [Full Calendar](/frontend-items/full-calendar).

## Amount, Currency, and Tax

In **General -> Amount & Currency**, select **Currency** and set **Currency Symbol**, **Currency Position**, **Number Of Decimal**, **Decimal Point**, and **Thousands Separator** to match your prices. For example, use two decimal places with a decimal point and comma thousands separator to display **1,250.00**.

Check that the currency used for payment is supported by your payment provider. Changing a displayed currency symbol does not convert prices or amounts.

If you charge tax, review these settings before entering event prices:

- **Activate Simple Tax**, under **General Settings**, enables entering tax rates directly for events and categories.
- **Show Price Including Tax**, under **Registration Settings**, controls whether event list and detail pages display tax-inclusive prices.
- **Setup Price** specifies whether the prices you enter are **Without tax** or **Tax Already Included**. This field appears when **Show Price Including Tax** is enabled.

For example, a price entered as 100 with a 10% tax rate produces a total of 110 when entered without tax. If 100 already includes tax, select **Tax Already Included** so tax is not added again. See [Tax](/payments-pricing/tax) for Simple Tax, Tax Rules, and EU VAT setup.

## General

### Email Settings

Check email delivery before accepting registrations. Joomla's mail configuration must work before Events Booking can send registration messages successfully.

| Setting | Recommended starting point |
| --- | --- |
| **Send Notification Emails** | Select **Enable** to send registration notifications to both administrators and registrants. Other options limit recipients or disable these notifications. An event can override this setting. |
| **From Name** | Leave blank to use the sender name from Joomla's Global Configuration, or enter the name registrants should recognize. |
| **From Email** | Leave blank to use Joomla's configured sender address. If you enter another address, make sure your mail service permits sending from it. |
| **Notification Emails** | Enter the administrator addresses that should receive registration notifications, separated by commas; for example, **events@example.com,accounts@example.com**. If left blank, notifications go to the sender email address used by Events Booking, unless recipients are specified for the event or its main category. |

By default, the sender address is **From Email** under **System -> Global Configuration -> Server -> Mail Settings** in Joomla. If you configure a custom sender in Events Booking or for an event, that sender address is used instead. When configuring a custom sender, enter both **From Name** and a valid **From Email**.

An event or its main category can override the notification recipients. Customize registration email subjects, bodies, and frontend messages under **Events Booking -> Setup -> Emails & Messages**. See [Emails & Messages](/emails-messages/configuration).

For group bookings, **Send Confirmation Email To All Group Members** controls whether members also receive confirmation emails. Each member needs an email address in their registration details. **Log Emails** can help investigate delivery problems; see [Notification Email Doesn't Work](/troubleshootings/notification-email-doesnt-work).

### Registration Workflow

Decide whether visitors should register for one event at a time or book several events in one checkout.

- Leave **Activate Shopping Cart** set to **No** for individual and group registration. Choose the allowed registration types for each event.
- Set **Activate Shopping Cart** to **Yes** to use a single checkout for several events. This replaces the separate individual and group registration workflow.
- Enable **User Registration Integration** if visitors should be able to create a Joomla account while registering. Account creation and permission to register for an event are separate choices; review the event's **Registration Access** as well.

For the first test, use individual registration and leave the shopping cart disabled unless your site specifically needs it. See [Events: Basic Concept](/basic-setup/events/basic-concept) before choosing a different workflow.

### Attendee Information and Registration Forms

| Setting | What to decide |
| --- | --- |
| **Collect Members Information In Group Registration** | Enable it to collect details for each attendee. Disable it if you only need the booking person's details and the number of places. An event can override this setting. |
| **Collect Members Information In Shopping Cart** | When using the cart, enable it if you need attendee details for the places being booked. Otherwise, checkout collects the booking person's information. |
| **Show Billing Step For Free Events** | Collect the booking person's billing details as well as member details for free group registrations. See the conditions below. |
| **Default Country** | Choose the country normally selected on registration forms. |
| **Auto Populate Registration Form Data** | Allow logged-in registrants to reuse available profile or previous registration data. |
| **Form Layout** and **Number Fields Per Row** | Choose the registration form's presentation, then check it on desktop and mobile. |

Free group registrations can skip the billing step when member information is collected, **Show Billing Step For Free Events** is **No**, and there are no fee fields or applicable late fees. If you disable member collection, the billing step remains necessary to collect the booking person's details.

Use **Custom Fields Assignment** to choose **Both**, **Only Categories**, or **Only Events** as the available assignment methods for registration fields. Configure the fields themselves under **Events Booking -> Setup -> Custom Fields**, including which fields appear for group members. [Custom fee fields](/basic-setup/custom-fields/custom-fee-fields) can also charge for options such as meals or additional workshops.

### Capacity During Online Payment

For events with limited places, review **Count Awaiting Payment Registration Time (Minutes)**. A positive value, such as **15**, temporarily includes recent Pending online registrations in the capacity check while customers complete payment. A value of **0** disables this extra count. Choose a period that gives customers enough time to pay without holding places unnecessarily after an abandoned checkout.

### Terms and Privacy

If registrants must accept your terms, enable **Show Term And Condition Checkbox** and select **Default Term And Condition Article**. Events can have their own terms.

Under **Privacy Policy (GDPR) Settings**, use **Show Privacy Policy Checkbox** with **Privacy Policy Article** or **Privacy URL** to link your privacy information. See [GDPR](/features/privacy-registration-protection/gdpr) for related options.

### Optional Features

Leave features you do not need disabled. The linked pages explain their setup and any limitations.

| Feature | When to configure it |
| --- | --- |
| **Enable Captcha** | Use a configured Joomla CAPTCHA plugin to help reduce form spam. See [Enable Captcha](/features/privacy-registration-protection/captcha), including the group registration compatibility notes. |
| **Enable Coupon** | Allow registrants to enter discount codes. See [Coupons](/payments-pricing/discounts/coupons). |
| **Activate Deposit Feature** | Accept an initial deposit with the remaining balance payable later. See [Deposit Payment](/payments-pricing/deposit-payment). |
| **Prevent Duplicate Registration** | Restrict repeat registration for an event. Check the behavior with your chosen registration workflow, including guest registrations, before relying on it. |
| **Activate Waiting List Feature** | Offer a waiting list when an event is full. See [Waiting List](/features/registration-options/waiting-list). |
| **Activate Recurring Events** | Create repeating events. See [Recurring Events](/basic-setup/events/recurring-events). |

## Event Display, Maps, and Defaults

- **Event visibility:** review **Hide Past Events**, **Show Upcoming Events**, and **Show Upcoming Events Until Event End Date** under **General Settings**. These control when events remain in lists; registration opening and closing dates are separate event settings.
- **Venue maps:** if you use locations, select **Map Provider** under **Map Settings**. The **Google Map** option has a **Google Map API Key** field; **OpenStreetMap** has its own tile server setting. See [Locations](/basic-setup/locations).
- **Frontend presentation:** the **Themes** tab controls event lists, calendars, event details, and registration history. For example, **Show Register Buttons** controls buttons on event lists, while **Show List Of Registrants** controls whether an attendee list is offered. Review what visitor information you want to display.
- **New event defaults:** under **Other Settings**, review **Default Registration Type**, **Default Access**, **Default Registration Access**, **Default Event Status**, and **Default Free Events Registration Status**. These supply starting values for new events; changing defaults does not update all existing events.

## Invoice Settings

If you need PDF invoices, open **Invoice Settings** and enable **Activate Invoice Feature**. Review when invoices should be generated as well as who should receive them.

| Setting | Purpose |
| --- | --- |
| **Always Generate Invoice** | Include free registrations and Pending registrations. This takes precedence over the paid-registration-only restriction below, but does not enable invoices for an event where invoicing is disabled. |
| **Generate Invoice For Paid Registration Only** | When enabled, with **Always Generate Invoice** disabled, do not generate invoices for Pending registrations. This matters for offline payments awaiting approval. |
| **Send Invoice To Registrants** | Attach invoices to registration emails when applicable. If disabled, account holders can use a Registration History page to download available invoices. |
| **Send Invoice To Administrator** | Send an invoice copy to the administrator. |
| **Invoice Start Number** | Set the starting invoice number. The default is 1. |
| **Invoice Format** | Customize the invoice layout for individual and group registration, including your business details and logo. |
| **Invoice Format (Shopping Cart)** | Customize the invoice layout used when the shopping cart is enabled. |

Test the resulting PDF and email attachments with your chosen payment method. For detailed instructions, see [Invoicing Integration](/payments-pricing/invoices/pdf-invoices).

## Other Configuration Tabs

Use these when your setup needs them:

| Tab | Purpose |
| --- | --- |
| **PDF Settings** | Choose the PDF font, margins, and related document settings. Check that the font supports your language. |
| **Tickets Settings** | Enable PDF tickets and email delivery, then customize the layout. See [PDF Tickets](/features/tickets-attendance-documents/tickets-pdf). |
| **Certificate Settings** | Enable certificates and configure their layout and download conditions. See [Certificates](/features/tickets-attendance-documents/certificates). |
| **Badge Settings** | Configure name badges, including paper size, badge dimensions, and layout. See [Name Badge](/features/tickets-attendance-documents/name-badge). |
| **Backend Submit Event Form** | Choose which fields and sections administrators see when editing events. Use this if a field mentioned in the guide is hidden. |
| **Submit Event Form Fields** | Choose fields for frontend event submission. See [Frontend Management](/frontend-management). |
| **Export Registrants Settings** | Select the fields and records to include when exporting registrations. |
| **Common Tags** | Define reusable values, such as your company name, for emails and messages. See [Emails & Messages](/emails-messages/configuration). |
| **EU Tax Rules** | Configure VAT rules when you need them. See [Tax](/payments-pricing/tax). |
| **SEF Router Settings** | Adjust Events Booking URL and menu routing settings when needed. |

![Configuration tabs example](configuration-tabs.png)

[View the full Configuration screenshot](configuration.png). The screenshot is an example; available tabs and labels may differ in your version.

Configure your **Download ID** on the **General** tab if you want to install extension updates through Joomla. See [Installation & Upgrade](/getting-started/installation#update).

## Next Step

Follow [Quick Setup](/getting-started/quick-setup) to create an event and check the complete registration process.
