---
title: Worldpay
visible: true
routes:
    default: "/basic-setup/payment-plugins/worldpay"
taxonomy:
    category: [docs]
---

The included **os_worldpay** plugin redirects registrants to Worldpay's hosted payment page. It uses a **Worldpay Installation ID** and **Callback Password**, rather than the credentials used by other Worldpay integrations.

You need a Worldpay installation that supports this hosted payment integration. Have its installation ID and payment response settings available before configuring the plugin.

## Plugin Configuration

1. Go to **Components -> Events Booking -> Payment Plugins** and open **os_worldpay**.
2. Set **Environment** to **Sandbox** for testing or **Live** for real payments.
3. Enter the **Worldpay Installation ID** for your installation.
4. Enter its **Callback Password**. This must match the password Worldpay sends with its payment response; the plugin checks the two values when confirming payment.
5. Configure **Icon**, **Payment Processing Fee ($)**, and **Payment Processing Fee (%)** if needed. See [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).
6. Set **Published** to **Yes** and save.

The plugin has one installation ID and one callback password field. Check both values when switching environments.

## Worldpay Account Configuration

These settings are configured in your Worldpay merchant account, separately from Events Booking:

1. Log in to your merchant account and edit the installation. In **Payment Response URL**, enter:

    ```text
    https://domain.com/index.php?option=com_eventbooking&task=payment_confirm&payment_method=os_worldpay&notify=1
    ```

    Replace `https://domain.com` with your site's URL, including any Joomla subfolder.

2. Select the **Payment Response enabled** checkbox.
3. Ensure that the payment response password matches **Callback Password** in the Events Booking plugin, then save the installation settings.

The URL must be reachable by Worldpay without a login or security challenge. If your merchant interface does not have these installation settings, ask Worldpay which integration your account supports before proceeding.

## Check a Payment

With **Environment** set to **Sandbox**, complete a registration for a paid event using the test payment details supplied for your Worldpay installation. Check the transaction in Worldpay and the registration's payment status in Events Booking.

Worldpay's payment response confirms the payment. If the registration remains unpaid, check that responses are enabled, the URL points to this website, and the callback passwords match. Switch to **Live** only after the test succeeds and your Worldpay installation is ready for live payments.
