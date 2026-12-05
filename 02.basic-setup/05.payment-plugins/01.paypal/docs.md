---
title: PayPal
media_order: 'os-paypal.png,open_exchange_rate_app_id.png,os_eb_paypal1.zip,os_eb_paypal2.zip,os_eb_paypal3.zip,os_eb_paypal4.zip,os_eb_paypal5.zip,paypal_rest_api_parameters.png'
visible: true
---

The included **os_paypal** plugin redirects registrants to PayPal to complete payment. PayPal confirms payment through **Instant Payment Notification (IPN)**.

## Choose a Test or Live Account

For testing, use a sandbox **business** account as the seller and a sandbox **personal** account as the buyer. Find these under **Testing Tools -> Sandbox Accounts** in the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/); see [PayPal's sandbox account guide](https://developer.paypal.com/sandbox-testing/accounts).

For live payments, use the real PayPal account that should receive your registration fees.

## Configure the Events Booking Plugin

Under **Events Booking -> Setup -> Payment Plugins**, open **os_paypal** and configure its **Basic** tab:

| Setting | What to enter or choose |
| --- | --- |
| **Environment** | **Sandbox** for testing; **Live** for real payments. |
| **PayPal Email** | In **Live**, enter the email or PayPal ID of the account that will receive payments. |
| **Sandbox PayPal Email** | In **Sandbox**, enter the sandbox business account's email or PayPal ID. |
| **Locale** | Defaults to `en_US`. When empty, the plugin uses the visitor's current language on multilingual sites, or `en_US` otherwise. |
| **Use Custom Certs** | Leave **No** unless support asks otherwise. |
| **Enable Log** | Leave **No** unless support requests troubleshooting logs. |

Only the email field for the selected **Environment** is displayed. For **Title**, **Access**, and publication, see [shared payment plugin settings](/basic-setup/payment-plugins#configure-and-publish-a-payment-method); for icons and fees, see [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).

**Receiving account overrides:** Events Booking uses the event's **PayPal Email** in **Advanced Settings** when filled in. Otherwise, it uses the main category's **PayPal Email**, falling back to the plugin account if both are empty. These overrides also apply in Sandbox mode, so check them before testing and restore the intended live accounts afterward.

![PayPal payment plugin configuration](os-paypal.png)

## Enable PayPal IPN

Events Booking sends PayPal the notification URL automatically. Returning to the thank-you page does not replace IPN confirmation.

<a id="requirements"></a>

Your website must be online and publicly accessible without a login, HTTP password, or security challenge so PayPal can deliver IPN. A local-only website cannot receive these notifications.

If IPN is disabled in your account, follow [PayPal's IPN setup instructions](https://developer.paypal.com/api/nvp-soap/ipn/IPNSetup/). If asked for an account-level notification URL, enter your site's `index.php` URL, for example `https://domain.com/index.php`, including any Joomla subfolder. Events Booking supplies the payment-specific URL with each payment.

## Check a Payment

1. Set **Environment** to **Sandbox**, enter the sandbox business account in **Sandbox PayPal Email**, and save.
2. Check the event and its main category for **PayPal Email** overrides. Clear them or replace them with the sandbox seller email, and note any live addresses so you can restore them.
3. Register for an event with a registration fee and pay using the sandbox buyer account.
4. Check the transaction in the sandbox seller account.
5. Under **Events Booking -> Registrants**, confirm that the registration is **Paid**.

### Go Live

1. Set **Environment** to **Live**, enter the real receiving account in **PayPal Email**, and save.
2. Restore any live event or category overrides you changed for testing, and make sure none still uses a sandbox account.

**Do not leave a website that accepts real registrations in Sandbox mode.** Sandbox payments do not collect real money.

## IPN Troubleshooting Instructions

If a payment succeeds in PayPal but the registration remains Pending, first check that PayPal can reach your site. If support requests diagnostic information:

1. Set **Enable Log** to **Yes** in the **os_paypal** plugin and save.
2. Register for an event and make a payment.
3. Log in to the PayPal account that receives the payment and open [IPN History](https://www.paypal.com/cgi-bin/webscr?cmd=_display-ipns-history).
4. Open the message for that payment and take a screenshot of its details.
5. Send the screenshot in your support ticket.
6. Set **Enable Log** back to **No** and save.

## Advanced Settings

The Client ID and Client Secret fields in **Advanced** are used for refunds from the administrator area. They are not required to accept payments.

In the PayPal Developer Dashboard, open **Apps & Credentials**, select the matching environment, and open or create a REST API app for the receiving business account. See [PayPal's credential instructions](https://developer.paypal.com/api/rest/#link-getclientidandclientsecret).

| Environment | Client ID field | Client Secret field |
| --- | --- | --- |
| Sandbox | **Sandbox Client ID** | **Sandbox Client Secret** |
| Live | **Client ID** | **Client Secret** |

Copy the app's Client ID and Client Secret into the fields for the **Environment** selected in the plugin's **Basic** tab, then save. Only the fields for that environment are displayed.

![PayPal REST API parameters](paypal_rest_api_parameters.png)

<a id="use-paypal-with-none-supported-currency"></a>

## Use PayPal with an Unsupported Currency

Check [PayPal's supported currencies](https://developer.paypal.com/docs/reports/reference/paypal-supported-currencies/). If your currency is outside the plugin's supported list, Events Booking converts the amount to USD using Open Exchange Rates.

Under **Events Booking -> Configuration -> General -> Other Settings**, configure:

| Setting | Value |
| --- | --- |
| **Open Exchange Rate APP ID** | App ID from your [Open Exchange Rates account](https://openexchangerates.org/account/app-ids). [Create an account](https://openexchangerates.org/signup/free) if needed. |
| **Default Exchange Rate** | Value of 1 USD in your currency, used if a current rate cannot be retrieved. Without it, the fallback is 1, which can charge the wrong amount. |

Make a test registration and check the USD amount in PayPal.

![Open Exchange Rates APP ID setting](open_exchange_rate_app_id.png)

## Extra PayPal Payment Plugins

For multiple PayPal methods with different accounts or fees, [duplicate the plugin](/basic-setup/payment-plugins#duplicate-a-payment-plugin). For a different account per event, use **PayPal Email** overrides as described above.

Separate packages also remain available:

- [os_eb_paypal1.zip](os_eb_paypal1.zip)
- [os_eb_paypal2.zip](os_eb_paypal2.zip)
- [os_eb_paypal3.zip](os_eb_paypal3.zip)
- [os_eb_paypal4.zip](os_eb_paypal4.zip)
- [os_eb_paypal5.zip](os_eb_paypal5.zip)
