---
title: 'Google Analytics Purchase'
visible: true
published: true
media_order: eb_googleanalyticspurchase_plugin_params.png
routes:
    default: "/integrations/analytics-tracking/google-analytics-purchase"
    aliases:
        - "/plugins/google-analytics-purchase"
taxonomy:
    category: [docs]
---

Use **Events Booking - Google Analytics Purchase** to send a [Google Analytics 4 purchase event](https://developers.google.com/analytics/devguides/collection/ga4/set-up-ecommerce) when someone completes a paid registration.

## Set Up

1. Go to **System -> Plugins**, open **Events Booking - Google Analytics Purchase**, and set:
   - **Load GA4 Google tag** (default **Yes**): choose **No** if your site, usually through its template, already loads the tag.
   - **Measurement ID**: your GA4 Measurement ID, such as `G-XXXXXXXXXX`. Required when the plugin loads the tag.
2. Enable the plugin.

![eb_googleanalyticspurchase_plugin_params](eb_googleanalyticspurchase_plugin_params.png "eb_googleanalyticspurchase_plugin_params")

## What Is Tracked

The event is sent from the **registration complete page** only when the registration is **paid in full** and its value is above zero. It includes the transaction ID, currency, value, tax, and the registered event or events.

These are not tracked: pending offline payments (even when you mark them paid later), free registrations, deposit payments, and registrations for which the visitor never sees the registration complete page, for example because the event redirects to a custom registration complete URL.

Make a test payment and check that the purchase appears in Google Analytics. The plugin does not ask for visitor consent itself, so make sure your cookie consent setup covers it.
