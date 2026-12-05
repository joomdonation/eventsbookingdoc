---
title: Authorize.Net
media_order: os-authnet.png
visible: true
---

The included **os_authnet** plugin processes card payments using Authorize.net's **Advanced Integration Method (AIM)**. It is separate from the [Authorize.net Accept Hosted plugin](/basic-setup/payment-plugins/authorize-net-accept-hosted).

Authorize.net lists AIM as a deprecated integration in its [upgrade guide](https://developer.authorize.net/api/upgrade_guide.html). Before setting up a new account with this plugin, confirm with Authorize.net that your account can use AIM.

## Get Your Authorize.net Credentials

1. Sign in to the [sandbox Merchant Interface](https://sandbox.authorize.net) for testing, or the [production Merchant Interface](https://account.authorize.net) for live payments.
2. Go to **Account -> Settings -> API Credentials & Keys**.
3. Copy your **API Login ID**. Generate a **New Transaction Key** if needed, complete the provider's verification steps, and copy the key.

Each environment has separate credentials, which differ from your account sign-in credentials. See [Authorize.net's credential instructions](https://developer.authorize.net/hello_world/common_setup_questions.html).

## Configure the Events Booking Plugin

Under **Events Booking -> Setup -> Payment Plugins**, open **os_authnet**. Select **Sandbox** or **Live** in **Environment** and enter the matching credentials:

| Environment | API Login field | Transaction Key field |
| --- | --- | --- |
| Sandbox | **Sandbox API Login** | **Sandbox Transaction Key** |
| Live | **API Login** | **Transaction Key** |

Only the selected environment's fields appear. Set **Published** to **Yes** and save. For icons and fees, see [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).

![Authorize.net](os-authnet.png)

## Check a Payment

With **Environment** set to **Sandbox**, register for a paid event and use a test card from [Authorize.net's testing guide](https://developer.authorize.net/hello_world/testing_guide.html). Use your own sandbox account credentials so you can inspect the transaction.

The plugin processes the gateway's payment response directly; it does not require the webhook setup described in the Accept Hosted guide. Check the sandbox transaction and the registration's payment status in Events Booking. Before going live, switch **Environment** to **Live** and enter your production **API Login** and **Transaction Key**.
