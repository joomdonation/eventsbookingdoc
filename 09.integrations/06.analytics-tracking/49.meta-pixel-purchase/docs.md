---
title: 'Meta Pixel Purchase'
visible: true
published: true
media_order: eb_metapixel_plugin_params.png
routes:
    default: "/integrations/analytics-tracking/meta-pixel-purchase"
    aliases:
        - "/plugins/meta-pixel-purchase"
taxonomy:
    category: [docs]
---

Use **Events Booking - Meta Pixel Purchase** to send a Meta Pixel **Purchase** event, with value and currency, when someone completes a registration.

## Set Up

1. Go to **System -> Plugins**, open **Events Booking - Meta Pixel Purchase**, and set:
   - **Load Pixel's base code** (default **Yes**): choose **No** if your site already loads the base code. With **Yes**, the plugin also tracks a **PageView** on the registration complete page.
   - **Pixel ID**: your Pixel ID. Required when the plugin loads the base code.
2. Enable the plugin.

![eb_metapixel_plugin_params](eb_metapixel_plugin_params.png "eb_metapixel_plugin_params")

## What Is Tracked

The event is sent when the visitor sees the **registration complete page**, once per registration in the same browser session.

**The plugin does not check payment status.** Pending offline payment and free registrations which reach that page are also reported as purchases, so these figures can differ from your actual revenue. Nothing is sent when you mark a registration paid later, or when the visitor is redirected to a custom registration complete URL.

Make a test registration and check the event in Meta Events Manager. The plugin does not ask for visitor consent itself, so make sure your cookie consent setup covers it.
