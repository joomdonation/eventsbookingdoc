---
title: 'Add New Event'

media_order: 'basic_information.png,group-registration-rates.png,misc.png,discount-settings.png,event-metadata.png,event-options.png,event-advanced-settings.png,event-messages.png'
taxonomy:
    category: [docs]
---

Create an event to publish its details and, when needed, accept registrations. You do not need to configure every field for a typical event. Start with its category, dates, price, capacity, and registration access, then add discounts and event-specific overrides as needed.

Go to **Events Booking -> Events -> Events** and click **New**, or click an existing event's title to edit it.

>>> If a field or tab described here is missing, open **Events Booking -> Configuration -> Backend Submit Event Form**. Features, enabled plugins, and the shopping cart workflow also affect which settings appear. See [Customize Event Form](/basic-setup/events/customize-event-form).

## Before You Start

- Create the [category](/basic-setup/categories) that will organize the event and supply its shared defaults.
- Create a [location](/basic-setup/locations) if the event needs venue information. You can also use **Add New Location** beside the event's **Location** selector.
- Choose the [registration workflow](/basic-setup/events/basic-concept). The example below uses individual/group registration with **Activate Shopping Cart** set to **No**.
- For a paid event, check currency, tax, and [payment plugins](/basic-setup/payment-plugins) before taking bookings.

## Required Fields and Defaults

To save an event, you must enter **Title**, select **Category**, and enter **Event Start Date**. A recurring event also needs its [recurrence settings](/basic-setup/events/recurring-events). If your site has only one category, it is selected automatically on a new event.

New events take several starting values from Configuration, including **Published** (from **Default Event Status**), **Registration Type**, **Access**, and **Registration Access**. **Default Event Status** is **Unpublished** unless you change it, so check **Published** before expecting a new event to appear on your site.

## Create a Typical Workshop

For example, create a two-hour workshop with 20 places and a price of 100 per person in your configured currency.

1. Enter **Title**, such as **Introduction to Joomla**, and select **Workshops** in **Category**. Leave **Alias** blank to generate it automatically.
2. Choose **Location** if applicable. Set **Event Start Date** to a future date at **09:00**, and **Event End Date** to the same date at **11:00**.
3. Leave **Registration Start Date** blank to open registration immediately. Set **Cut Off Date** to the previous day at **17:00** if you need time to prepare the attendee list.
4. Enter **100** in **Price**, or **0** for a free test. Set **Event Capacity** to **20**.
5. Select **Both Individual and Group Registration** if visitors can book for themselves or a team. Leave group rates empty initially to charge the same base price per person.
6. Add a **Short Description** for listings and a **Description** with the agenda, audience, and what attendees should bring. Select an image if needed.
7. In **Misc**, set **Access** and **Registration Access** to **Public** for an event open to everyone, set **Published** to **Yes**, and leave **Hidden** set to **No**.
8. Click **Save & Close**, then complete the checks at the end of this page.

For a free event, also review **Free Events Registration Status**: choose **Paid** to accept registrations immediately or **Pending** if an administrator must approve them. This field is available with individual/group registration.

## Basic Information

The **Basic Information** tab contains the event details, group rates, recurrence settings when enabled, and **Misc** settings.

| Property | Description |
| --- | --- |
| **Title** | Enter the event name visitors see. |
| **Alias** | Used in the event details URL. Leave blank to generate it from the title. Avoid changing it after sharing links without considering the effect on those links. |
| **Category** | Select the main category. It contributes to event URLs, supplies shared settings, and is used for category-based registration field assignment. |
| **Additional Categories** | Let visitors find the same event under other categories. These do not supply the main category's shared defaults or create separate registrations. |
| **Image** | Select or upload an event image. Events Booking generates a thumbnail; image display depends on your layout and display settings. |
| **Image ALT Text** | Describe the event image for visitors using screen readers. |
| **Location** | Select a saved venue, or leave unselected if no venue is needed. Venue details and maps depend on your frontend settings and map provider. |
| **Event Start Date** | Set both the start date and time. Registration closes at this time when **Cut Off Date** is empty. |
| **Event End Date** | Set the end date and time when applicable. Leave empty if you do not want an end date displayed. It does not set the registration deadline. |
| **Registration Start Date** | Leave empty for registration to open immediately once the event is available, or enter a future opening date and time. |
| **Cut Off Date** | Set the registration deadline. To accept bookings after the event starts, explicitly set this later than **Event Start Date**. |
| **Price** | Base price per person. Enter **0** for a free event. Without group rates or a fixed group price, the base group amount is this price multiplied by group size. Tax, discounts, and custom fee fields can change the final total. |
| **Price Text** | Optional text displayed instead of the numeric price, such as **From 100**. This changes the price description, not the amount charged. |
| **Event Capacity** | Maximum number of places, including group attendees. **0** means unlimited capacity. See the capacity explanation below. |
| **Private Booking Count** | Number of places booked outside Events Booking. For example, enter **3** to reserve three of the 20 places for telephone bookings. This reduces availability without creating registrant records. |
| **Tax Rate** | Simple tax percentage, available when **Activate Simple Tax** is enabled. If the event's rate is not greater than **0**, the main category's rate is used when available. Leaving it empty does not necessarily make the event tax-free. See [Tax](/payments-pricing/tax). |
| **Registration Type** | **Both Individual and Group Registration**, **Only Individual Registration**, **Only Group Registration**, or **Disable Registration**. Individual/group choices apply to that workflow; **Disable Registration** also stops cart registration. |
| **Custom Registration Handle URL** | Send visitors to an external registration page when they click Register. Leave empty for registration through Events Booking. Test the destination before publishing. |
| **Attachment** | Upload a file or select an available attachment to send with registration emails. To also display downloads on the frontend, enable **Show Attachment In Frontend** on the **Themes** tab in Configuration. An enabled attachments plugin can provide its own interface. |
| **Short Description** | Summary for event lists, such as category and upcoming events pages. |
| **Description** | Full details for the event page. If empty, Events Booking uses the short description. |

The **Basic Information** tab can also show reminder fields, such as **Send First Reminder**. See [Setup Reminder](/emails-messages/email-reminders) before using them.

![Basic Information](basic_information.png)

### Capacity and Available Places

Capacity counts people, rather than the number of bookings. A group of four uses four places. Paid registrations and Pending registrations using offline payment methods count toward the limit, together with **Private Booking Count**. Recent Pending online payments can also hold places according to **Count Awaiting Payment Registration Time (Minutes)** in Configuration.

For example, a capacity of **20**, three private bookings, and a confirmed group of four leave **13** places, before any other counted registrations or temporary payment holds. If you need a queue after the event fills, configure the [Waiting List](/features/registration-options/waiting-list).

## Group Registration Rates

Use **Group Registration Rates** to change the base price per person by group size. Keep **Fixed Group Price** empty when using this example.

With **Price** set to **100**, enter:

| Registrants Number | Rate/Person |
| --- | --- |
| 2 | 90 |
| 4 | 80 |
| 6 | 70 |

Groups of two or three pay 90 per person, groups of four or five pay 80, and groups of six or more pay 70. One individual pays 100. For example, four attendees have a base total of **4 × 80 = 320**, before tax, discounts, and extras.

![Group Registration Rate](group-registration-rates.png)

Test the group sizes immediately below and at a rate boundary to confirm the intended price.

## Misc

| Property | Description |
| --- | --- |
| **Event Password** | Require a password before registration. Check the frontend flow after setting it. |
| **Access** | Who can view the event. Use **Public** if everyone should be able to view it. |
| **Registration Access** | Who can register. For example, **Public** viewing with **Registered** registration lets visitors read the details but requires a site account to book. |
| **Featured** | Mark the event as featured. Its placement depends on the list's ordering settings. |
| **Hidden** | Hide the event from normal event lists while retaining direct-link access for permitted visitors. Share its details URL or create an event menu item in a menu that is not displayed. This is not an account-based access restriction. |
| **Published** | Publish the event to make it available on the frontend, subject to access, language, publication dates, and list filters. |
| **Created By** | Joomla user recorded as the event creator. Review this if you use creator notifications or frontend event management. |
| **Min Number Of Registrants For Group Registration** | Minimum group size; the fallback is **2**. |
| **Max Number Of Registrants For Group Registration** | Maximum group size. Leave empty for no separate group-size limit; event capacity still applies. |
| **Free Events Registration Status** | **Paid** accepts free registrations immediately; **Pending** requires approval. Available with individual/group registration. |
| **Enable Cancel Registration** | Allow registrants to cancel their bookings. Set **Cancel Before Date** to the deadline; if you leave it empty, the event start date and time are used. See [Enable Cancel Registration](/features/registration-options/customer-cancellation). |
| **Publish Up** / **Publish Down** | Optional dates and times controlling the event's publication window. These are separate from registration opening and closing dates. |

![Misc settings](misc.png)

Deposit settings appear when the deposit feature is enabled. See [Deposit Payment](/payments-pricing/deposit-payment) before choosing a deposit amount and deadline.

## Discount Settings

Open the **Discount Setting** tab to configure member discounts, early booking discounts, and late fees. These alter the registration amount; they do not replace the base **Price**.

| Property | Description |
| --- | --- |
| **Member Discount Groups** | Joomla user groups eligible for the configured member discount. If no groups are selected, logged-in users are eligible. |
| **Discount Amount(s)** | Choose **Percent** or **Amount**. Enter one value for all eligible groups, or comma-separated values matching the selected groups. For example, **20,30** gives the first selected group 20% and the second 30% when **Percent** is selected. |
| **Members Discount Apply For** | Choose whether the member discount applies to each member or the registration as a whole. This setting is available with individual/group registration. |
| **Early Bird Discount** / **Early Bird Discount Date** | Fixed or percentage discount for registration by the configured deadline. |
| **Early Bird Discount Apply For** | Choose how the early bird discount applies to a group registration. |
| **Late Fee Amount** / **Late Fee Date** | Additional fixed or percentage charge from the configured date. For example, a fixed fee of **10** increases a base amount of **100** to **110** before other adjustments. |

![Discount Settings](discount-settings.png)

Check both an eligible and an ineligible account when testing member discounts. If you combine discounts, group rates, tax, or extras, check the final total for each booking type you offer.

## Metadata

Use **Browser Page Title**, **Page Heading**, **Keywords**, **Meta Description**, and **Robots** to customize the event page's title and metadata. Leave them at their defaults unless the event needs different values. These settings work like the corresponding Joomla article settings.

![Event Meta Data](event-metadata.png "event-metadata")

## Options

Use **Options** for event-specific registration choices. Where a selector offers **Use Global**, leave it selected to follow Configuration; choose another value only when this event needs different behavior. For a first event, you can usually keep the defaults.

| Property | Description |
| --- | --- |
| **Enable Invoice** | Keep **Yes** unless this event should not have invoices. Shown when the invoice feature is activated and the shopping cart is off. |
| **User Registration Integration** | Let visitors enter a username and password on the registration form to create a site account. Shown when the shopping cart is off. |
| **Enable Coupon** | Follow the global setting, allow coupons for individual registration, group registration, or both, or disable them. See [Coupons](/payments-pricing/discounts/coupons). |
| **Deposit Amount Apply For** | Apply the deposit to **Each Member** or **Each Registration**. Shown when the deposit feature is activated and the shopping cart is off. |
| **Enable Waiting List** | Override the global waiting list setting. See [Waiting List](/features/registration-options/waiting-list). |
| **Collect Members Information In Group Registration** | Choose whether group bookings collect details for each member. With the shopping cart on, use the cart setting described in [Basic Concept](/basic-setup/events/basic-concept). |
| **Prevent Duplicate Registration** | Override the global duplicate registration setting. |
| **Send Notification Emails** | Follow the global setting, enable notifications, send them only to the administrator or only to registrants, or disable them. |
| **Enable Terms and Conditions For This Event** | Choose whether registrants must accept terms and conditions, or follow the global setting. |
| **Terms And Conditions** | The Joomla article containing the terms for this event. |
| **Generate ICS file** | Send registrants a calendar (ICS) file with their registration email. |
| **Reduce Registration Process** | Shorten registration for free events: logged-in users can register individually by clicking the register button, and group registration skips the group billing step. |
| **Enable Countdown** | Show a countdown timer on the event details page. |

Some of these fields can be hidden through **Backend Submit Event Form** in Configuration.

For example, enable member information for a training course that needs each attendee's name, even if other events only collect the booking person's details. See [Custom Fields](/basic-setup/custom-fields) to choose the fields each attendee completes.

![Event Options](event-options.png "event-options")

## Advanced Settings

Use **Advanced Settings** when this event needs different payment, sender, or currency settings. The fallback depends on the field; an empty value does not always mean the feature is disabled.

| Property | Description |
| --- | --- |
| **Payment Methods** | Select the methods for this event. If empty, Events Booking uses the main category's selection, or all published methods if the category does not restrict them. |
| **Fixed Group Price** | Enter a positive amount to use one base total for a group regardless of group size. Leave empty to use normal per-person or group-rate pricing. Check tax, discounts, and extras separately. |
| **PayPal Email** | Recipient account for the PayPal payment plugin. If empty, use the main category's PayPal email, then the plugin account. This is not a general override for every PayPal integration. |
| **Notification Emails** | Comma-separated administrator recipients. Overrides the main category and global recipients; leave empty to follow those defaults. |
| **From Name** / **From Email** | Custom email sender for this event. Configure both together and use an address your mail service permits. Otherwise, retain the configured sender defaults. |
| **Reply To Email** | Address that receives replies to the emails sent by the system for this event. |
| **Currency** / **Currency Symbol** | Override the event's currency and displayed symbol. Check provider support and test checkout; these settings do not convert entered prices. |

![Event Advanced Settings](event-advanced-settings.png "event-advanced-settings")

## Messages

Customize registration messages and email text for this event only when needed. For each supported message, Events Booking uses the first nonempty value in this order:

1. The event's message.
2. The main category's message.
3. The global message under **Events Booking -> Emails & Messages**.

For example, enter special arrival instructions for one workshop and leave other fields empty to keep the shared wording. Use supported [email tags](/email-tags/common-tags) and complete a test registration to check the rendered message.

![Event Messages](event-messages.png "event-messages")

## Other Tabs

These tabs appear only when the related feature is in use. Configure them only when the event needs them.

| Tab | When it appears |
| --- | --- |
| **Extra Information** | **Enable Event Custom Fields** is **Yes** in Configuration. It holds your [event custom fields](/basic-setup/events/event-custom-fields). If **Display Event Custom Fields In Separate Tab** is **No** under **Backend Submit Event Form**, the fields appear on **Basic Information** instead. |
| **Tickets Settings**, **Certificate Settings**, **Badge Settings** | The corresponding ticket, certificate, or badge feature is activated. |
| **Event Custom Settings** | Your site has a custom settings layout added to the event form. A standard installation does not need this tab. |
| Translation and plugin tabs | Your site is multilingual, or an enabled plugin adds its own event settings. |

## Check the Event Before Accepting Registrations

1. Open your event list and event details page as a visitor. Check the title, category, image, location, dates, descriptions, and displayed price.
2. Confirm that registration opens and closes at the intended times. If a button is missing, check **Registration Type**, **Registration Access**, opening and cut-off dates, capacity, and whether list registration buttons are enabled in Configuration.
3. Complete one test booking for each registration type you allow. For a group, confirm the attendee fields, group-size limits, and total. For the cart, check quantities and checkout across events.
4. For a paid event, use a payment provider's test environment where supported, or test the offline payment workflow. Check the actual total and resulting registration status.
5. Confirm that the booking appears against the correct event, the expected number of places is used, and the registrant and administrator receive the intended emails and attachments.

Review and remove test registrations as appropriate before opening bookings to visitors. [Quick Setup](/getting-started/quick-setup) provides the wider setup and menu-item walkthrough.
