---
title: 'Add New Event'
taxonomy:
    category:
        - docs
media_order: 'basic_information.png,group-registration-rates.png,misc.png,discount-settings.png,event-metadata.png,event-options.png,event-advanced-settings.png,event-messages.png'
---

Create an event to publish its details and accept registrations. Go to **Events Booking -> Events -> Events** and click **New**, or open an event to edit it.

## Before You Start

Create a published [category](/basic-setup/categories) and, if needed, a shared [location](/basic-setup/locations). Choose the site's [registration workflow](/basic-setup/events/basic-concept); for paid events, configure [payment plugins](/basic-setup/payment-plugins) and review [tax settings](/basic-setup/tax-rules).

<a id="required-fields-and-defaults"></a>
<a id="create-a-typical-workshop"></a>

<a id="event-main-settings"></a>

## Add or Edit an Event

Start on **Basic Information**; **Misc** and **Group Registration Rates** are sections within this tab. New events use Configuration's initial defaults, including **Default Event Status**, which defaults to **Unpublished**. Changing those defaults does not update saved events.

| Main setting | Guidance |
| --- | --- |
| **Title**, **Category**, **Event Start Date** | Required. A sole available category is selected automatically; leave **Alias** blank to generate it. |
| **Additional Categories** | List the same event elsewhere, sharing its capacity and registrations. |
| **Image**, **Image ALT Text**, **Short Description**, **Description** | Add an illustration, listing summary, and full event details. |
| **Location** | Optional shared venue; **Add New Location** creates one without leaving the form. |
| Event and registration dates | Set the schedule and booking window; see [Dates](#event-dates) or [events without a specific date](#undated-events). |
| **Price** | Base price per person; **0** is free before paid extras or late fees. |
| **Registration Type** | Allow individual registration, group registration, both, or disable registration. Individual/group choices apply with the cart off. |
| **Event Capacity** | Limit places or leave unlimited; see [Capacity](#event-capacity). |
| **Group Registration Rates** | Optional per-person prices by group size; see [Group Pricing](#group-pricing). |
| Group size limits (**Misc**) | Set **Min Number Of Registrants For Group Registration** and **Max Number Of Registrants For Group Registration**. **0** means a minimum of two for groups and no separate maximum. Positive limits also apply to cart quantities. |
| **Payment Methods** (**Advanced Settings**) | Restrict methods for individual/group bookings when needed; see [Overrides](#event-overrides). |
| **Published**, **Hidden**, **Access**, **Registration Access** | Control listing visibility and who can view or book; see [Visibility](#event-visibility). |

![Event title and category selection](basic_information.png?crop=35,115,1110,450)

[View the full screenshot](basic_information.png). See the [Event Settings Reference](#event-fields) for remaining fields.

<a id="discount-settings"></a>

## Discount Setting

Discounts apply to this event. Member eligibility uses the logged-in booking person's Joomla groups, including for group bookings; attendees' memberships are not checked separately. Use [Coupons](/basic-setup/coupons) for discount codes.

| Setting | Guidance |
| --- | --- |
| **Member Discount Groups** | Select eligible groups. Empty allows all logged-in users. |
| **Discount Amount(s)** | One amount for all groups, or comma-separated amounts in selected-group order. Choose **%** or the currency symbol; **0** gives no member discount. |
| **Members Discount Apply For** | **Each Member** discounts every place; **Each Registration** discounts the first attendee's amount. For fixed discounts, this means per place or once per booking. Cart checkout discounts all places. |
| **Early Bird Discount** / **Early Bird Discount Date** | Percentage or fixed discount until the specified deadline. **0** disables it. |
| **Early Bird Discount Apply For** | Same group scope choices as member discounts; available with individual/group registration when supported by the site's event fields. Cart checkout discounts all places. |
| **Late Fee Amount** / **Late Fee Date** | Percentage or fixed surcharge from the specified date. **0** disables it. |

Select **Author** first and **Editor** second, enter **20,30**, and choose **%**: **Author receives 20% off; Editor receives 30% off**. A base price of **100** becomes **80** or **70**, before other adjustments. Users in both groups receive **30%**, not 50%; users in neither receive no member discount. A single value **20** gives both groups 20%. Keep each amount matched to its group's position when changing the selection.

![Author and Editor groups with discounts of 20,30 percent](discount-settings.png?resize=1000)

[View the full-size screenshot](discount-settings.png).

For Membership Pro subscribers, assign a dedicated group using its [Joomla Groups plugin](https://docs.joomdonation.com/membershippro/features/joomla-groups-integration), then select that group here.

<a id="group-pricing"></a>

## Group Registration Rates

On **Basic Information**, set per-person price thresholds. For example, with **Price** **100**, rates of **2 -> 90**, **4 -> 80**, and **6 -> 70** charge groups of two or three 90 each, four or five 80 each, and six or more 70 each. Cart quantities also use these thresholds.

![Group registration rate fields](group-registration-rates.png?resize=650)

A positive **Fixed Group Price** on **Advanced Settings** replaces per-person group pricing with one base total; empty or **0** keeps per-person pricing. It does not apply to cart checkout. Tax, discounts, and extras can still change the total.

<a id="event-dates"></a>

## Dates

**Event Start Date** and **Event End Date** describe the schedule. Use one event for several days attended with one booking, or [Recurring Events](/basic-setup/events/recurring-events) for separately bookable dates.

An empty **Registration Start Date** opens booking immediately. An empty **Cut Off Date** closes booking at the event start; enter a later cut-off to accept later bookings. The end date does not extend registration. Past-event list filters can still hide a bookable event.

<a id="undated-events"></a>

### Events Without a Specific Date

Use an undated event when the date has not been decided, or when visitors can register without choosing a scheduled date.

Set **Event Start Date** to the special value **2099-12-31 00:00:00** (**YYYY-MM-DD HH:MM:SS**). Enter the date portion using the format shown in your form, and set both the hour and minute to **00**. Leave **Event End Date** empty unless an end date is needed. Events Booking displays **To Be Confirmed** instead of this special date in its standard event date display and email date tags. A different time is treated as an ordinary dated event.

**To Be Confirmed** is the text defined by the **EB_TBC** language item. To change it, go to **Events Booking -> Translation**, find **EB_TBC**, and replace its text with your preferred wording.

<a id="event-capacity"></a>

## Capacity and Available Places

**Event Capacity** counts people; **0** is unlimited. **Paid** registrations, **Pending** offline registrations, and **Private Booking Count** use places. Groups count their attendees once; waiting-list registrations do not occupy confirmed places. Private bookings reserve places without registrant records.

**Count Awaiting Payment Registration Time (Minutes)** in Configuration can also hold places for recent Pending online payments; **0** disables these holds. This can close booking before the displayed confirmed count reaches capacity. Configure [Waiting List](/basic-setup/waiting-list) separately if needed.

<a id="event-visibility"></a>

## Visibility

**Access** controls viewing; **Registration Access** controls booking. **Public** viewing with **Registered** booking access requires an account only to register. Category access does not replace event access.

**Hidden** removes normal listings but allows permitted direct-link access. **Event Password** separately protects registration. **Publish Up** and **Publish Down** set publication dates, not registration deadlines. Menu item and module filters further control listings; publishing creates no menu item.

<a id="other-tabs"></a>

## Additional Settings Tabs

| Tab | Purpose and details |
| --- | --- |
| **Discount Setting** | Member discounts, early bird discounts, and late fees; [setup below](#discount-settings). |
| **Metadata** | Page titles, search metadata, and calendar content; [reference](#event-metadata). |
| **Options** | Coupons, waiting lists, attendee information, and other registration choices; [reference](#event-options). |
| **Advanced Settings** | Payments, currency, sender addresses, and invoices; [reference](#event-advanced). |
| **Messages** | Event-specific registration messages and email text; [reference](#event-messages). |
| **Extra Information** | Additional event details; [Event Custom Fields](/basic-setup/events/event-custom-fields). |
| **Tickets Settings**, **Certificate Settings**, **Badge Settings** | Event overrides for [tickets](/advanced-features/tickets-pdf), [certificates](/advanced-features/certificates), and [name badges](/advanced-features/name-badge); each guide explains global and event settings. |
| **Translation** | Translated content and messages; [Multilingual](/advanced-features/multilingual). |

<a id="event-overrides"></a>

## Overrides

Parent and additional categories do not supply defaults. Empty values and **Use Global** behave as follows:

| Setting | Priority or consequence |
| --- | --- |
| **Payment Methods** | Individual/group registration: event, main category, then published methods available to the visitor. Cart checkout ignores event/category restrictions. |
| **PayPal Email** | Event, main category, then the **PayPal** plugin account; applies to that payment plugin. |
| **Notification Emails** | Event, main category, then global recipients. If all are empty, use the effective sender address. Replaces recipients rather than adding to them. |
| **From Name** / **From Email**, **Reply To Email** | Set both sender fields for an event override; otherwise use Events Booking's configured sender, then Joomla mail settings. Empty reply address uses global **Reply To Email**. |
| **Messages** | Event, main category, then [Emails & Messages](/basic-setup/emails-messages). Empty retains shared text; reminder text does not enable delivery. |
| **Tax Rate** | With **Activate Simple Tax**: positive event rate, otherwise main category rate. Both **0** means no simple tax. |
| **Use Global** selectors | Follow Configuration until explicitly overridden. Applies only where this choice is offered. |
| **Currency** / **Currency Symbol** | Override global currency for individual/group payment and display; no price conversion. Saving a different currency with no symbol uses its code as the symbol. Cart checkout uses global currency. |
| **Invoice Format** | Event layout, then global layout for individual/group bookings. Cart invoices use the global cart layout. |

## Check the Event Before Accepting Registrations

Complete a test booking for each workflow you offer, checking totals, attendee fields, places used, and emails. For payment, use a provider's test environment where supported and verify the registration status; a payment return alone does not establish successful payment. Test discount eligibility and rate boundaries, then remove test registrations as appropriate.

## Common Issues

| Symptom | What to check |
| --- | --- |
| Event missing from lists | Publication, **Hidden**, access, language, and menu/module date and category filters. |
| Registration button missing | **Registration Type**, **Registration Access**, opening/cut-off dates, capacity including private bookings and payment holds, and list registration button settings in Configuration. Cancelled events cannot accept bookings. |
| Group size or cart quantity unavailable | Remaining capacity, group limits, and **Prevent Duplicate Registration**, which limits cart quantities to one. |
| Field or tab missing | **Configuration -> Backend Submit Event Form**, workflow, and feature prerequisites. Hiding a field does not clear its saved value. See [Customize Event Form](/basic-setup/events/customize-event-form). |

<a id="event-fields"></a>

<a id="full-settings-reference"></a>

## Event Settings Reference

Use these tables for field lookup. Discounts and specialized features are covered above.

### Basic Information

#### Event Detail

| Field | Description |
| --- | --- |
| **Title** | Enter the event name visitors see. |
| **Alias** | Used in the event details URL. Leave blank to generate it from the title. Avoid changing it after sharing links without considering the effect on those links. |
| **Category** | Select the main category. It contributes to event URLs, supplies shared settings, and is used for category-based registration field assignment. |
| **Additional Categories** | Let visitors find the same event under other categories. These do not supply the main category's shared defaults or create separate registrations. |
| **Image** | Select or upload an event image. Events Booking generates a thumbnail; image display depends on your layout and display settings. |
| **Image ALT Text** | Describe the event image for visitors using screen readers. |
| **Location** | Select a saved venue, or leave unselected if no venue is needed. Venue details and maps depend on your frontend settings and map provider. |
| **Event Start Date** | Event start date and time; see [Dates](#event-dates). |
| **Event End Date** | Optional end date and time. |
| **Registration Start Date** | Optional booking opening date; see [Dates](#event-dates). |
| **Cut Off Date** | Optional booking deadline; see [Dates](#event-dates). |
| **Price** | Base price per person. Enter **0** for a free event. Without group rates or a fixed group price, the base group amount is this price multiplied by group size. Tax, discounts, and custom fee fields can change the final total. |
| **Price Text** | Optional text displayed instead of the numeric price, such as **From 100**. This changes the price description, not the amount charged. |
| **Tax Rate** | Simple tax percentage, shown when **Activate Simple Tax** is enabled. See [Overrides](#event-overrides) and [Tax](/basic-setup/tax-rules). |
| **Event Capacity** | Place limit; see [Capacity](#event-capacity) for counting and unlimited capacity. |
| **Private Booking Count** | Places reserved outside Events Booking; see [Capacity](#event-capacity). |
| **Waiting List Capacity** | Maximum waiting-list places; **0** means no separate queue limit. Hidden by default under **Backend Submit Event Form**. This does not enable the waiting list; see [Waiting List](/basic-setup/waiting-list). |
| **Registration Type** | **Both Individual and Group Registration**, **Only Individual Registration**, **Only Group Registration**, or **Disable Registration**. Individual/group choices apply to that workflow; **Disable Registration** also stops cart registration. |
| **Custom Registration Handle URL** | Send visitors to an external registration page when they click Register. Leave empty for registration through Events Booking. Test the destination before publishing. |
| **Custom Event Detail URL** | Replace the event details link with a page built elsewhere. Separate from the registration destination. Hidden by default under **Backend Submit Event Form**. |
| **Attachment** | Upload a file or select an available attachment to send with registration emails. To also display downloads on the frontend, enable **Show Attachment In Frontend** on the **Themes** tab in Configuration. Use **Delete?** to remove the current event attachment. The attachments plugin replaces this standard attachment interface when enabled. |
| **Send First Reminder**, **Send Second Reminder**, **Send Third Reminder** | Set an interval, unit, and delivery before or after the event starts; **0** disables that reminder. Delivery requires the reminder plugin or scheduled task; see [Setup Reminder](/basic-setup/auto-reminder). Fourth to sixth reminders appear after being added through [Tools](/tools). |
| **Enable SMS** | Allow SMS reminders for this event. Appears when the SMS reminder plugin is enabled or its scheduled task is available; see [SMS Reminder](/basic-setup/sms-reminder). |
| **Short Description** | Summary for event lists, such as category and upcoming events pages. |
| **Description** | Full details for the event page. If empty, Events Booking uses the short description. |

#### Misc

| Field | Description |
| --- | --- |
| **Event Password** | Require a password before registration. Check the frontend flow after setting it. |
| **Access** | Who can view the event. Use **Public** if everyone should be able to view it. |
| **Registration Access** | Who can register. For example, **Public** viewing with **Registered** registration lets visitors read the details but requires a site account to book. |
| **Featured** | Mark the event as featured. Its placement depends on the list's ordering settings. |
| **Hidden** | Hide the event from normal event lists while retaining direct-link access for permitted visitors. Share its details URL or create an event menu item in a menu that is not displayed. This is not an account-based access restriction. |
| **Language** | Event language, or **All**; shown on multilingual sites. See [Multilingual](/advanced-features/multilingual). |
| **Published** | Publish the event to make it available on the frontend, subject to access, language, publication dates, and list filters. |
| **Created By** | Joomla user recorded as the event creator. Review this if you use creator notifications or frontend event management. |
| **Min Number Of Registrants For Group Registration** | Minimum group size; see [main settings](#event-main-settings) for defaults and cart scope. |
| **Max Number Of Registrants For Group Registration** | Maximum group size; see [main settings](#event-main-settings) for defaults and cart scope. |
| **Free Events Registration Status** | **Paid** accepts free registrations immediately; **Pending** requires approval. Available with individual/group registration. |
| **Deposit Amount** | Deposit as a percentage (**%**) or fixed amount (currency symbol); shown when deposits are activated. See [Deposit Payment](/basic-setup/deposit-payment). |
| **Deposit Until Date** | Optional deadline after which deposit payment is no longer offered; shown when deposits are activated. |
| **Enable Cancel Registration** | Allow registrants to cancel their bookings; see [Enable Cancel Registration](/basic-setup/enable-cancel-registration). |
| **Cancel Before Date** | Cancellation deadline, shown when cancellation is enabled. If empty, the event start date and time are used. |
| **Publish Up** / **Publish Down** | Optional dates and times controlling the event's publication window. These are separate from registration opening and closing dates. |
| **Registrant Edit Close Date** | Optional deadline for frontend registration editing. Registrant managers are exempt; empty imposes no event-specific deadline. |
| **Registration Complete URL** | Absolute URL replacing the normal completion page in individual/group registration. Empty shows the configured thank-you message. |
| **Offline Payment Registration Complete URL** | Separate completion URL for Pending offline registrations. Takes priority over **Registration Complete URL** for those registrations. Empty uses that URL or the normal offline thank-you message. |

[View the Misc screenshot](misc.png).

<a id="event-metadata"></a>

### Metadata

| Field | Description |
| --- | --- |
| Browser Page Title | Optional browser title for the event page. |
| Page Heading | Optional event page heading. |
| ICS Content | Calendar file description; empty uses **Short Description**. This does not enable sending the file; use **Generate ICS file** on **Options**. |
| Keywords | Meta keywords for the event page. |
| Meta Description | Meta description for the event page. |
| Robots | Robots instruction for the event page; **Use Global** follows the site's setting. |

[View the Metadata screenshot](event-metadata.png).

<a id="event-options"></a>

### Options

See [Overrides](#event-overrides) for **Use Global** behavior.

| Field | Description |
| --- | --- |
| **Enable Invoice** | Keep **Yes** unless this event should not have invoices. Shown when the invoice feature is activated and the shopping cart is off. |
| **User Registration Integration** | Let visitors enter a username and password on the registration form to create a site account. Shown when the shopping cart is off. |
| **Enable Coupon** | Follow the global setting, allow coupons for individual registration, group registration, or both, or disable them. Cart checkout shows its coupon field if at least one event allows coupons; individual/group distinctions do not apply there. See [Coupons](/basic-setup/coupons). |
| **Deposit Amount Apply For** | Apply the deposit to **Each Member** or **Each Registration**. Shown when the deposit feature is activated and the shopping cart is off. |
| **Enable Waiting List** | Override the global waiting list setting. See [Waiting List](/basic-setup/waiting-list). |
| **Collect Members Information In Group Registration** | Choose whether group bookings collect details for each member. With the shopping cart on, use the cart setting described in [Basic Concept](/basic-setup/events/basic-concept). |
| **Prevent Duplicate Registration** | Prevent an already-registered logged-in user from booking again, or follow Configuration. In the cart, enabling this also limits the event quantity to **1**, so disable it for events where visitors must book several places. |
| **Send Notification Emails** | Follow the global setting, enable notifications, send them only to the administrator or only to registrants, or disable them. |
| **Enable Terms and Conditions For This Event** | Choose whether registrants must accept terms and conditions, or follow the global setting. |
| **Terms And Conditions** | The Joomla article containing the terms for this event. |
| **Generate ICS file** | Send registrants a calendar (ICS) file with their registration email. |
| **Reduce Registration Process** | Shorten individual/group registration for free events. Logged-in individual registration can skip the form when no paid fields or multiple ticket types require it; group registration skips the billing step. |
| **Enable Countdown** | Show a countdown timer on the event details page. |

[View the Options screenshot](event-options.png).

<a id="event-advanced"></a>

### Advanced Settings

See [Overrides](#event-overrides) for payment, tax, message, and currency priority.

| Field | Description |
| --- | --- |
| **Payment Methods** | Methods offered for this event; see [Overrides](#event-overrides) for fallback and cart scope. |
| **Fixed Group Price** | Optional base total per group; see [Group Registration Rates](#group-pricing). |
| **Currency** / **Currency Symbol** | Payment currency and display symbol; see [Overrides](#event-overrides). |
| **PayPal Email** | Recipient account for the **PayPal** plugin; see [Overrides](#event-overrides). |
| **Authorize.net API Login** / **Authorize.net Transaction Key** | Legacy event credentials, shown only when both are already stored on the event. Normally configure credentials in the payment plugin. |
| **From Name** / **From Email** | Event email sender; use an address your mail service permits. See [Overrides](#event-overrides). |
| **Reply To Email** | Reply address for event emails; see [Overrides](#event-overrides). |
| **Notification Emails** | Comma-separated registration notification recipients; see [Overrides](#event-overrides). |
| **Invoice Format** | Invoice layout when invoicing is activated; see [Overrides](#event-overrides) and [Invoice Integration](/basic-setup/invoice-integration). |

[View the Advanced Settings screenshot](event-advanced-settings.png).

<a id="event-messages"></a>

### Messages

Event-specific registration messages, emails, and reminder text. See [Overrides](#event-overrides) for priority, [Emails & Messages](/basic-setup/emails-messages) and [email tags](/email-tags/common-tags) for content, and [Setup Reminder](/basic-setup/auto-reminder) for delivery.

[View the Messages screenshot](event-messages.png).
