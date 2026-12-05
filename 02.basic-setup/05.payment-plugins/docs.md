---
title: 'Payment Plugins'
media_order: 'payment-plugins.png,install-payment-plugin.png'
taxonomy:
    category:
        - docs
---

Payment plugins let registrants pay online or arrange payment offline, for example by bank transfer. Configure each method under **Events Booking -> Setup -> Payment Plugins**, then choose where to offer it.

![Payment Plugins management screen](payment-plugins.png)

## Choose Your Payment Methods

Use the guide for your provider. For online payments, your account must support the plugin's integration and the currency you want to charge.

Events Booking includes these five plugins:

| Guide | Payment method |
| --- | --- |
| [PayPal](/basic-setup/payment-plugins/paypal) | Registrants leave your website to pay on PayPal. |
| [Authorize.Net](/basic-setup/payment-plugins/authorize-net) | Card payments through Authorize.net AIM. |
| [Offline Payment](/basic-setup/payment-plugins/offline-payment) | Collect payment yourself, such as by bank transfer or in cash. |
| [Eway](/basic-setup/payment-plugins/eway) | Card payments through Eway Direct XML. |
| [Worldpay](/basic-setup/payment-plugins/worldpay) | Redirect to Worldpay's hosted payment page. |

Additional plugins are [available separately](https://joomdonation.com/payment-plugins/events-booking-payment-plugins.html); their guides are listed below.

## Before You Take Paid Registrations

1. Go to **Events Booking -> Configuration -> General -> Amount & Currency** and set **Currency** and **Currency Symbol**. An event can override the currency in **Advanced Settings**; shopping cart checkout uses the Configuration currency.
2. [Publish at least one payment method](#configure-and-publish-a-payment-method) that your registrants are allowed to access.

Check registration status under **Events Booking -> Registrants**:

| Status | Meaning |
| --- | --- |
| **Pending** | Payment has not been confirmed. For offline payments, the registration awaits your confirmation; for online payments, payment is incomplete or its confirmation has not arrived. |
| **Paid** | Payment has been confirmed, or the registration was approved without waiting for payment (for example, by the Offline Payment **Registration Status** setting). |

A Pending offline registration takes a place in the event; a Pending online registration does not.

<a id="configure-and-publish-a-payment-method"></a>

## Configure and Publish a Payment Method

Open the plugin by its **Name**, such as **os_paypal**, and follow its guide for account credentials and any required notifications. Configure these shared fields:

| Setting | What to enter or choose |
| --- | --- |
| **Title** | The label registrants see, such as **Credit Card** or **Bank Transfer**. **Name** is the internal identifier. |
| **Access** | **Public** includes guests; other access levels restrict who can use the method. |
| **Published** | Set to **Yes** when ready. Unpublish methods you do not offer. |

Publication and access apply alongside the event and category restrictions below.

## Assign Payment Methods to Events and Categories

For individual and group registration, Events Booking determines the available methods in this order:

| Selection | Result |
| --- | --- |
| Event specifies methods | Use the event's selection. |
| Event selection is empty and its main category specifies methods | Use the main category's selection. |
| Neither specifies methods | Offer all published methods the registrant can access. |

Set an event's **Payment Methods** in **Advanced Settings**, or its main category's selection in **General**. For example, select PayPal and Offline Payment to offer online payment and bank transfer.

Only published methods accessible to the registrant are offered, whichever selection applies.

On an event, **All Payment Methods** works like an empty selection: the main category's restriction still applies. To offer more methods than the category allows, select them individually. On a category, **All Payment Methods** removes the restriction.

**Shopping cart checkout** offers all published methods accessible to the registrant, regardless of event and category selections.

## Test Before Accepting Payments

Register for an event with a registration fee and complete payment using the provider's test environment. Check the transaction in the provider account and the registration's **Paid** status in Events Booking; reaching the thank-you page alone does not confirm payment.

For notifications or webhooks, use a publicly accessible URL, including any Joomla subfolder, without a login or security challenge. Follow the plugin guide for the required URL and event types.

Before going live, select the live environment and enter its credentials and any separate live webhook settings. For Offline Payment, check the instructions and expected registration status instead.

## Common Tasks

### Common Plugin Parameters

The five included plugins share these parameters. Additional plugins may use different labels.

| Parameter | Purpose |
| --- | --- |
| **Icon** | Display an image instead of the payment method title. |
| **Payment Processing Fee ($)** | Fixed fee charged to registrants for this method. |
| **Payment Processing Fee (%)** | Percentage fee charged to registrants for this method. |

The included online plugins use **Environment** (**Sandbox** or **Live**); Offline Payment uses **Registration Status**. Provider-specific settings are covered in each guide.

### Change the Title of a Payment Plugin

Open the plugin, change **Title** to a label registrants recognize, such as **Credit Card** or **Bank Transfer**, and save.

### Translate Payment Plugin Title

1. Use a language item such as `OS_PAYPAL` as the plugin's **Title**, and save.
2. Go to **Events Booking -> Translation**, click **New Item**, enter that language item, and save.
3. Translate the language item into the languages used on your site.

### Using Icons for Payment Methods

Select an image in **Icon**. Upload custom images to `media/com_eventbooking/assets/images/paymentmethods` to make them available in the list.

### Select a Payment Plugin by Default

The first available method in the Payment Plugins ordering is selected by default. Move your preferred method above the others; availability still depends on access and event/category selection.

<a id="duplicate-a-payment-plugin"></a>

### Duplicate a Payment Plugin

Use **Duplicate** to create another method with its own **Title**, account settings, or fees: for example, **Bank Transfer** and **Pay at the Venue**. Copies start unpublished. Configure and publish the copy, then assign it where needed. For online copies, also configure any required notification URLs for that method.

<a id="install-new-payment-plugin"></a>

## Install New Payment Plugin

Install additional payment plugins with Events Booking's own installer:

1. Go to **Events Booking -> Setup -> Payment Plugins**.
2. Scroll to **Install New Plugin** at the bottom of the page.
3. Select the plugin ZIP package. If the download is labelled **unzip_first**, extract it first and select the installable ZIP named in the plugin's guide.
4. Click **Install**.
5. Open the installed plugin, configure it as described in its guide, and publish it when ready. Newly installed methods are unpublished.

![Install Payment Plugin](install-payment-plugin.png)

## Additional Payment Plugin Guides

- [PayPal Pro](/basic-setup/payment-plugins/paypal-pro): Card payments through PayPal.
- [Stripe](/basic-setup/payment-plugins/stripe): Card payments through Stripe.
- [Stripe Checkout](/basic-setup/payment-plugins/stripe-checkout): Payment on Stripe's hosted checkout page.
- [PayPal Expanded Checkout](/basic-setup/payment-plugins/paypal-expanded-checkout): Account credentials and payment screen settings.
- [Payrexx](/basic-setup/payment-plugins/payrexx): Payments through your Payrexx instance.
- [Square Hosted Checkout](/basic-setup/payment-plugins/square-hosted-checkout): Payment on a Square-hosted checkout page.
- [Authorize.net Accept Hosted](/basic-setup/payment-plugins/authorize-net-accept-hosted): Payment through an Authorize.net-hosted payment form.
- [Rapyd Hosted Checkout](/basic-setup/payment-plugins/rapyd-hosted-checkout): Payment on Rapyd's hosted checkout page.
- [Mollie](/basic-setup/payment-plugins/mollie): Payments through Mollie.
- [Redsys](/basic-setup/payment-plugins/redsys): Payments through Redsys.
