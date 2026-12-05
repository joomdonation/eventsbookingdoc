---
title: 'Payment Plugins'
media_order: 'payment-plugins.png,install-payment-plugin.png'

routes:
    default: "/basic-setup/payment-plugins"
taxonomy:
    category: [docs]
---

Payment plugins determine how registrants pay for their event registrations. You can offer online payments, offline methods such as bank transfer, or a combination of both. Configure the methods once, then choose which ones are available for each event or category.

To manage payment methods, go to **Events Booking -> Setup -> Payment Plugins**.

![Payment Plugins management screen](payment-plugins.png)

## Before You Take Paid Registrations

1. Set your currency. Go to **Events Booking -> Configuration -> General -> Amount & Currency** and choose **Currency** and **Currency Symbol**. An individual event can use a different currency, set in its **Advanced Settings** tab; shopping cart checkout uses the currency from Configuration.
2. Publish at least one payment method that your registrants are allowed to access.

Registrations have a payment status that you can check under **Events Booking -> Registrants**:

| Status | Meaning |
| --- | --- |
| **Pending** | Payment has not been confirmed. With Offline Payment, the registration is waiting for you to confirm it. With an online method, the payment was not completed or its confirmation has not been received. |
| **Paid** | The payment has been confirmed, or the registration was approved without waiting for payment (for example, by the Offline Payment **Registration Status** setting). |

A Pending offline registration takes a place in the event. A Pending online payment does not.

## Choose Your Payment Methods

Start with the payment provider you already use, or choose **Offline Payment** if you will collect payment yourself. For an online provider, check that your account supports the integration used by the plugin and the currency you want to charge.

Events Booking includes these five payment plugins:

| Guide | When to use it |
| --- | --- |
| [PayPal](/basic-setup/payment-plugins/paypal) | Redirect registrants to PayPal Payments Standard to pay. |
| [Authorize.Net](/basic-setup/payment-plugins/authorize-net) | Process card payments using the Authorize.net AIM integration. |
| [Offline Payment](/basic-setup/payment-plugins/offline-payment) | Collect payment yourself, for example by bank transfer or in cash. |
| [Eway](/basic-setup/payment-plugins/eway) | Process card payments using Eway's Direct XML integration and a Customer ID. |
| [Worldpay](/basic-setup/payment-plugins/worldpay) | Redirect registrants to the Worldpay hosted payment page associated with your installation. |

Additional payment plugins are available separately. See [Events Booking Payment Plugins](https://joomdonation.com/payment-plugins/events-booking-payment-plugins.html) for availability and pricing. Guides for these plugins appear at the end of this page.

## Configure and Publish a Payment Method

1. Click the plugin's **Name**, such as **os_paypal**, to edit it.
2. Enter a clear **Title** for registrants, such as **Credit Card** or **Bank Transfer**. The **Name** identifies the plugin internally; the **Title** is the label registrants see.
3. Follow the individual plugin guide to enter its account settings. For online methods, use the test environment while checking your setup.
4. Set **Access** to **Public** if the method should be available to everyone, including guests. A more restrictive access level limits who can use it.
5. Set **Published** to **Yes** and save your changes.

Unpublish methods you do not intend to offer. Click their published status icon in the **Published** column, or select their checkboxes and click **Unpublish** in the toolbar. You can publish them again later.

Publishing makes a method available for selection; event and category settings can still restrict where it is offered.

## Assign Payment Methods to Events and Categories

For a normal event registration, Events Booking uses the following selection:

| Setting | Result |
| --- | --- |
| The event specifies payment methods | Use the event's selection. |
| The event selection is empty and its main category specifies payment methods | Use the main category's selection. |
| Neither specifies payment methods | Allow all published methods that the registrant can access. |

To offer particular methods for an event, go to **Events Booking -> Events**, edit the event, and open **Advanced Settings**. Choose the methods in **Payment Methods** and save. For example, select both PayPal and Offline Payment to offer a choice between online payment and bank transfer.

To share a selection across events, edit their main category under **Events Booking -> Setup -> Categories** and set **Payment Methods** in the **General** tab. Leave the individual events' selection empty to use the category setting.

On a category, select **All Payment Methods** to remove any restriction. On an event, selecting **All Payment Methods** works the same as leaving the selection empty, so a restricted main category selection still applies. To offer more methods on one event than its category allows, select each of those methods individually. Only published methods accessible to the registrant are offered in every case.

These assignment rules apply to the individual and group registration forms. **Shopping cart checkout** offers all published methods accessible to the registrant; it does not apply individual event or category payment method selections. Check the methods offered during cart checkout as part of your setup test.

## Test Before Accepting Payments

For online payments, complete a registration for a paid event through your website using the provider's test environment. Check both the transaction in the provider account and the registration under **Events Booking -> Registrants**. A return to the thank-you page alone does not establish that a provider notification has been processed.

For plugins that use payment notifications or webhooks, the provider must be able to reach the notification URL. Include any Joomla subfolder in URLs entered in the provider account, and ensure the URL is accessible without a login or security challenge. Follow the plugin guide for the notification type and URL it requires.

Before accepting real payments, switch to the live environment and enter the matching live credentials. Where the provider requires separate live webhook settings, configure those too. Test Offline Payment by checking the registration status and payment instructions instead of an online transaction.

## Common Tasks

### Common Plugin Parameters

All five included plugins have these parameters. Additional plugins may use different labels or offer more settings.

| Parameter | Description |
| --- | --- |
| **Icon** | Choose an image to display instead of the payment method title on the registration form. |
| **Payment Processing Fee ($)** | Enter a fixed payment processing fee to charge registrants. |
| **Payment Processing Fee (%)** | Enter a percentage payment processing fee to charge registrants. |

PayPal, Authorize.net, Eway, and Worldpay use **Environment** to select **Sandbox** for testing or **Live** for real payments. PayPal and Authorize.net show separate credential fields for the selected environment. Offline Payment has **Registration Status** instead of **Environment**.

### Change the Title of a Payment Plugin

Open the plugin, change **Title**, and save. Use a label that helps registrants recognize the method, such as **Credit Card** instead of a provider name they may not know.

### Translate Payment Plugin Title

To show a translated title:

1. Use a language item as the plugin's **Title**, such as `OS_PAYPAL`.
2. Go to **Events Booking -> Translation** and click **New Item**. Enter the language item used for the title and save.
3. Translate that language item into the languages used on your site.

### Using Icons for Payment Methods

Open the plugin and select an image in **Icon**. To add your own image, upload it to `media/com_eventbooking/assets/images/paymentmethods`, then select it from the list and save.

### Select a Payment Plugin by Default

The first available payment method in the configured ordering is selected by default. To prefer a different method, move it above the others in the Payment Plugins list. The default still depends on which methods are available for that event and registrant.

### Duplicate a Payment Plugin

To offer multiple methods using the same plugin, select it in the Payment Plugins list and click **Duplicate**. Open the copy, give it a distinct **Title**, and adjust its account settings or fees as needed. The copy is initially unpublished; publish it when it is ready, then assign it to the appropriate events or categories.

For example, duplicate Offline Payment to offer **Bank Transfer** and **Pay at the Venue**, or duplicate an online plugin to use separate account settings. For copied online plugins, follow the provider setup requirements for each method, including any notification URLs.

## Install New Payment Plugin

Install additional Events Booking payment plugins from the component's Payment Plugins page:

1. Go to **Events Booking -> Setup -> Payment Plugins**.
2. Scroll to **Install New Plugin** at the bottom of the page.
3. Use the file chooser to select the plugin ZIP package. If the download is labelled **unzip_first**, extract it first and select the installable plugin ZIP specified in its guide.
4. Click **Install**.
5. Open the installed plugin, configure it, and publish it when ready. Newly installed methods are unpublished by default.

![Install Payment Plugin](install-payment-plugin.png)

## Additional Payment Plugin Guides

The following guides cover plugins available separately:

- [PayPal Pro](/basic-setup/payment-plugins/paypal-pro): API signature credentials.
- [Stripe](/basic-setup/payment-plugins/stripe): API key setup.
- [Stripe Checkout](/basic-setup/payment-plugins/stripe-checkout): API keys, webhook setup, testing, and troubleshooting.
- [PayPal Expanded Checkout](/basic-setup/payment-plugins/paypal-expanded-checkout): account credentials and payment screen settings.
- [Payrexx](/basic-setup/payment-plugins/payrexx): instance name, API key, and webhook setup.
- [Square Hosted Checkout](/basic-setup/payment-plugins/square-hosted-checkout): app credentials, location, and webhook setup.
- [Authorize.net Accept Hosted](/basic-setup/payment-plugins/authorize-net-accept-hosted): installation files, credentials, and webhook setup.
- [Rapyd Hosted Checkout](/basic-setup/payment-plugins/rapyd-hosted-checkout): account credentials and webhook setup.
- [Mollie](/basic-setup/payment-plugins/mollie): installation and plugin settings screenshot.
- [Redsys](/basic-setup/payment-plugins/redsys): installation and plugin settings screenshot.
