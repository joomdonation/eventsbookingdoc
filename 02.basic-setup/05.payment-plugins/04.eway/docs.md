---
title: Eway
media_order: os-eway.png
visible: true
---

The included **os_eway** plugin processes card payments using Eway's **Direct XML** integration. Its account setting is **Customer ID**. It does not use the API key and password described in Eway's current Rapid API documentation.

Before configuring a new account, ask Eway to confirm that it supports Direct XML and provide the Customer ID and test details for that integration. Eway identifies Direct XML as a legacy API in its [integration information](https://www.eway.com.au/advanced-cybersecurity/pci-dss/).

## Configure the Events Booking Plugin

Under **Events Booking -> Setup -> Payment Plugins**, open **os_eway**:

| Setting | What to enter or choose |
| --- | --- |
| **Environment** | **Sandbox** for testing; **Live** for real payments. |
| **Customer ID** | Replace the default `87654321` with the ID supplied by Eway for your account and selected environment. There is one field; update it when switching environments if Eway supplies different IDs. |

Set **Published** to **Yes** and save. For icons and fees, see [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).

![Eway Payment Plugin](os-eway.png)

## Check a Payment

Use **Sandbox** and Eway's test details for Direct XML to complete a registration for a paid event. The plugin processes Eway's response directly; there is no webhook URL to configure in this plugin.

Check the registration's payment status in Events Booking. Before accepting real payments, select **Live**, enter the live **Customer ID**, and save.
