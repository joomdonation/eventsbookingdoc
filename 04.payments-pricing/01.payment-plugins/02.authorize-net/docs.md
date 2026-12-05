---
title: Authorize.Net
media_order: os-authnet.png
visible: true
routes:
    default: "/basic-setup/payment-plugins/authorize-net"
taxonomy:
    category: [docs]
---

The included **os_authnet** plugin processes card payments using Authorize.net's **Advanced Integration Method (AIM)**. It is separate from the [Authorize.net Accept Hosted plugin](/basic-setup/payment-plugins/authorize-net-accept-hosted).

Authorize.net lists AIM as a deprecated integration in its [upgrade guide](https://developer.authorize.net/api/upgrade_guide.html). Before setting up a new account with this plugin, confirm with Authorize.net that your account can use AIM.

## Get Your Authorize.net Credentials

For testing, use an Authorize.net sandbox account. For real payments, use your production merchant account. These accounts have separate credentials.

1. Sign in to the [sandbox Merchant Interface](https://sandbox.authorize.net) for testing, or the [production Merchant Interface](https://account.authorize.net) for live payments.
2. Go to **Account -> Settings -> API Credentials & Keys**.
3. Copy your **API Login ID**. Generate a **New Transaction Key** if needed and complete the provider's verification steps.

See [Authorize.net's credential instructions](https://developer.authorize.net/hello_world/common_setup_questions.html) for details. These API credentials are different from the username and password you use to sign in to the Merchant Interface.

## Configure the Events Booking Plugin

1. Go to **Components -> Events Booking -> Payment Plugins** and open **os_authnet**.
2. Set **Environment** to **Sandbox** for testing or **Live** for real payments.
3. Enter the credentials for that environment:

    | Environment | API Login Parameter | Transaction Key Parameter |
    | --- | --- | --- |
    | Sandbox | **Sandbox API Login** | **Sandbox Transaction Key** |
    | Live | **API Login** | **Transaction Key** |

    Only the credential fields for the selected environment are displayed.

4. Configure **Icon**, **Payment Processing Fee ($)**, and **Payment Processing Fee (%)** if needed. See [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).
5. Set **Published** to **Yes** and save.

![Authorize.net](os-authnet.png)

## Check a Payment

With **Environment** set to **Sandbox**, register for a paid event and use a test card from [Authorize.net's testing guide](https://developer.authorize.net/hello_world/testing_guide.html). Use your own sandbox account credentials so you can inspect the transaction.

The plugin processes the gateway's payment response directly; it does not require the webhook setup described in the Accept Hosted guide. Check the sandbox transaction and the registration's payment status in Events Booking. Before going live, switch **Environment** to **Live** and enter your production **API Login** and **Transaction Key**.
