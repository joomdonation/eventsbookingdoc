---
title: Eway
media_order: os-eway.png
visible: true
routes:
    default: "/basic-setup/payment-plugins/eway"
taxonomy:
    category: [docs]
---

The included **os_eway** plugin processes card payments using Eway's **Direct XML** integration. Its account setting is **Customer ID**. It does not use the API key and password described in Eway's current Rapid API documentation.

Before configuring a new account, ask Eway to confirm that it supports Direct XML and provide the Customer ID and test details for that integration. Eway identifies Direct XML as a legacy API in its [integration information](https://www.eway.com.au/advanced-cybersecurity/pci-dss/).

## Configure the Events Booking Plugin

1. Go to **Components -> Events Booking -> Payment Plugins** and open **os_eway**.
2. Set **Environment** to **Sandbox** for test payments or **Live** for real payments.
3. In **Customer ID**, enter the ID supplied for the environment you are using. The plugin has one Customer ID field; replace its value when switching environments if Eway gives you different IDs.
4. Configure **Icon**, **Payment Processing Fee ($)**, and **Payment Processing Fee (%)** if needed. See [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).
5. Set **Published** to **Yes** and save.

![Eway Payment Plugin](os-eway.png)

## Check a Payment

Use **Sandbox** and Eway's test details for Direct XML to complete a registration for a paid event. The plugin processes Eway's response directly; there is no webhook URL to configure in this plugin.

Check the registration's payment status in Events Booking. Before accepting real payments, select **Live**, enter the live **Customer ID**, and save.
