---
title: 'Events Booking - Billit'
published: true
media_order: 'plugin_params.png,data_mapping.png'
---

This plugin uses the [Billit API](https://www.billit.eu/) to generate Peppol-compliant invoices. After a registration payment succeeds, it sends the registration and payment details to Billit, which creates an invoice in your account.

The plugin is available separately from the **Paid Add-ons** tab on the [Events Booking product page](https://joomdonation.com/joomla-extensions/events-booking-joomla-events-registration.html). Install the package, then configure **Events Booking - Billit** before enabling it.

Go to **System -> Plugins**, open **Events Booking - Billit**, and enter the settings described below.

## Basic Information

![plugin_params](plugin_params.png "plugin_params")

Follow the [Billit API Key and Party ID instructions](https://docs.billit.be/docs/partyid-and-key), then enter your account's **API Key** and **Party ID** in the plugin. Set **Environment** to **Sandbox** or **Live** as appropriate.

## Data Mapping

In addition to the standard name and address fields, configure registration custom fields for the registrant's **VAT Number** and **Street Number**. Select these fields in the plugin's **Data Mapping** parameters so it can read the corresponding values.

After completing the setup, enable the plugin and save your changes.

