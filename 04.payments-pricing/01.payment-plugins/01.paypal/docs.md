---
title: PayPal
media_order: 'os-paypal.png,open_exchange_rate_app_id.png,os_eb_paypal1.zip,os_eb_paypal2.zip,os_eb_paypal3.zip,os_eb_paypal4.zip,os_eb_paypal5.zip,paypal_rest_api_parameters.png'
visible: true
routes:
    default: "/basic-setup/payment-plugins/paypal"
taxonomy:
    category: [docs]
---

The included **os_paypal** plugin uses **PayPal Payments Standard**. Registrants leave your website to pay on PayPal, and PayPal sends an **Instant Payment Notification (IPN)** back to Events Booking to confirm the payment.

## Choose a Test or Live Account

For testing, use a sandbox **business** account to receive payments and a separate sandbox **personal** account as the buyer. Find or create these in **Testing Tools -> Sandbox Accounts** in the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/). See [PayPal's sandbox account guide](https://developer.paypal.com/sandbox-testing/accounts).

For real payments, use the PayPal account that should receive your event registration payments. Sandbox accounts do not receive real money.

## Configure the Events Booking Plugin

Go to **Events Booking -> Setup -> Payment Plugins**, open **os_paypal**, and configure the following settings:

1. **Environment**: Set to **Sandbox** for test payments or **Live** for real payments.
2. **PayPal Email**: When **Environment** is **Live**, enter the PayPal ID or email address of the account that will receive payments.
3. **Sandbox PayPal Email**: When **Environment** is **Sandbox**, enter the PayPal ID or email address of your sandbox account.
4. **Locale**: Enter the PayPal locale, for example `en_US` (the default). If you leave it empty, a multilingual site uses the visitor's current language; other sites use `en_US`.
5. **Use Custom Certs**: Leave this set to **No** unless our support team asks you to enable it.
6. **Enable Log**: Leave this set to **No** unless our support team asks you to enable logging for troubleshooting.

Only the PayPal email field for the selected **Environment** is displayed.

Configure **Icon**, **Payment Processing Fee ($)**, and **Payment Processing Fee (%)** if needed. See [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).

Check the **Title** and **Access** settings, set **Published** to **Yes**, and save your changes. See [Configure and Publish a Payment Method](/basic-setup/payment-plugins#configure-and-publish-a-payment-method).

![PayPal payment plugin configuration](os-paypal.png)

## Check a Payment

1. Set **Environment** to **Sandbox** and enter the seller's email in **Sandbox PayPal Email**.
2. Register for a paid event on your website and pay using the sandbox buyer account.
3. Check the transaction in the sandbox seller account and the registration's payment status under **Events Booking -> Registrants**.

Check any **PayPal Email** overrides on the event and its main category before testing: these override the plugin's account even in Sandbox mode. Use sandbox seller details for the test, then restore the intended live account details before accepting real payments.

Before going live, set **Environment** to **Live** and enter the real receiving account in **PayPal Email**. Check any event or category overrides again. Do not leave a site that accepts real registrations in **Sandbox** mode.

## Advanced Settings

The Client ID and Client Secret fields are used for administrator refunds; they are not required for the normal Payments Standard payment redirect.

If you have a PayPal business account, follow [PayPal's instructions for getting a Client ID and Client Secret](https://developer.paypal.com/api/rest/#link-getclientidandclientsecret). Enter these credentials in the **Advanced** tab of the **os_paypal** payment plugin to allow administrators to refund registration payments from the site's administrator area.

In the PayPal Developer Dashboard, open **Apps & Credentials**, select the matching **Sandbox** or **Live** environment, then open or create a REST API app. Copy its Client ID and Client Secret into the fields for the **Environment** selected in the plugin's **Basic** tab:

| Environment | Client ID Parameter | Client Secret Parameter |
| --- | --- | --- |
| Sandbox | **Sandbox Client ID** | **Sandbox Client Secret** |
| Live | **Client ID** | **Client Secret** |

Only the fields for the selected environment are displayed. Use credentials from the PayPal account that receives the payments, then save your changes.

![PayPal REST API parameters](paypal_rest_api_parameters.png "PayPal REST API parameters")

## Enable PayPal IPN

Events Booking supplies its payment-specific notification URL to PayPal automatically. Payment confirmation depends on PayPal reaching this URL; the registrant returning to your site is not a substitute for IPN.

In some cases, IPN might be disabled in your PayPal account. If you need to enable it, for example at the request of our support team, follow the [PayPal IPN setup instructions](https://developer.paypal.com/api/nvp-soap/ipn/IPNSetup/). When PayPal asks for the IPN URL, enter your site's URL, for example `https://domain.com/index.php`. Replace `https://domain.com` with your site's URL.

## IPN Troubleshooting Instructions

If PayPal payments are not working on your site, our support team may ask you to collect information to help investigate the issue:

1. Log in to your site's administrator area and go to **Events Booking -> Setup -> Payment Plugins**. Open **os_paypal** and set **Enable Log** to **Yes**, then save your changes.
2. Register for an event and make a payment.
3. Log in to the PayPal account that receives the payment and open the [IPN History page](https://www.paypal.com/cgi-bin/webscr?cmd=_display-ipns-history).
4. Find the IPN message for that payment, open its details, and take a screenshot.
5. Send us the screenshot in a support ticket. We will use it to guide you through the next checks.

After troubleshooting, set **Enable Log** back to **No** and save your changes.

## Requirements

- Your site must be hosted on a publicly accessible server. PayPal cannot reach a site on your local computer to notify Events Booking about payments.
- Your site must be in online mode so that PayPal can send payment notifications to Events Booking.
- Your site's frontend must be accessible without password protection, such as an `.htaccess` password. This protection is sometimes used during development, but it prevents PayPal from sending payment notifications to Events Booking.

<a id="use-paypal-with-none-supported-currency"></a>

## Use PayPal with an Unsupported Currency

Check that PayPal can accept your chosen currency using its [supported currencies list](https://developer.paypal.com/docs/reports/reference/paypal-supported-currencies/). If the currency is not in the plugin's supported currency list, Events Booking converts the payment amount to USD before sending it to PayPal. Events Booking uses [Open Exchange Rates](https://openexchangerates.org/) for this conversion. To use the service:

1. [Register for a free Open Exchange Rates account](https://openexchangerates.org/signup/free).
2. Check your email for the APP ID, or log in and open the [App IDs page](https://openexchangerates.org/account/app-ids). Enter the APP ID in **Open Exchange Rate APP ID** under **Events Booking -> Configuration -> General -> Other Settings** and save.

![Open Exchange Rates APP ID setting](open_exchange_rate_app_id.png "Open Exchange Rates APP ID setting")

In the same section, set **Default Exchange Rate** to the value of 1 USD in your currency. It is used if a current rate cannot be retrieved; without it, a rate of 1 is assumed, which would charge the wrong amount. Make a test registration and check the USD amount shown by PayPal.

## Extra PayPal Payment Plugins

You may need multiple PayPal methods, for example to use different payment processing fees. On versions with the **Duplicate** toolbar button, you can [duplicate the existing plugin](/basic-setup/payment-plugins#duplicate-a-payment-plugin) and configure the copy.

If you only need to use a different PayPal account for each event, you do not need these additional PayPal payment plugins. Edit the event, open the **Advanced Settings** tab, and enter the receiving account in **PayPal Email**. The event email takes precedence over its main category's **PayPal Email**, which takes precedence over the plugin setting.

The additional plugin packages below remain available if you need to install a separate plugin:

- [os_eb_paypal1.zip](os_eb_paypal1.zip)
- [os_eb_paypal2.zip](os_eb_paypal2.zip)
- [os_eb_paypal3.zip](os_eb_paypal3.zip)
- [os_eb_paypal4.zip](os_eb_paypal4.zip)
- [os_eb_paypal5.zip](os_eb_paypal5.zip)
