---
title: 'Conversion Tracking Code'
published: true
routes:
    default: "/integrations/analytics-tracking/conversion-tracking-code"
    aliases:
        - "/basic-setup/conversion-tracking-code"
taxonomy:
    category: [docs]
---

Conversion tracking runs your chosen tracking code on the registration completion page. Use it to report completed bookings to an analytics or advertising service.

Reaching this page is different from a payment provider confirming payment. An offline booking can reach it while still **Pending**, and a customer may return before an online payment notification has been processed. Choose the tracking approach that matches what you want to measure.

## Add Custom Tracking Code

1. Go to **Events Booking -> Configuration**.
2. On **General**, find **Conversion Tracking Code**.
3. Enter the complete code required by your tracking integration, including script tags where required, and save.
4. Complete a test booking and inspect the generated page and the tracking service's test tools.

Events Booking replaces supported placeholders before inserting the code. Common values are:

| Tag | Value |
| --- | --- |
| `[ID]` | Registration record ID. |
| `[TRANSACTION_ID]` | Payment transaction ID, when recorded. It may be empty before payment confirmation or for an offline booking. |
| `[TOTAL_AMOUNT]` | Registration amount before discounts and tax. |
| `[DISCOUNT_AMOUNT]` | Discount amount. |
| `[TAX_AMOUNT]` | Tax amount. |
| `[AMOUNT]` | Final registration amount after the price adjustments. For a deposit booking, do not assume this is only the amount collected now. |
| `[PAYMENT_PROCESSING_FEE]` | Payment processing fee, if configured. |
| `[ITEM_NAME]` | Payment description. |

The monetary tags above are supplied as numeric amounts for tracking. Other registration/email tags can also be available; see [Email Tags](/email-tags). If a tag inserts a name or other text into JavaScript, ensure your code safely handles quotes and special characters. Use the tracking provider's current official implementation instructions for its required code.

You can use [Conditional Text](/emails-messages/conditional-text) to restrict custom output based on a registration value, but a page-based condition does not replace payment confirmation or a later server-side event.

## Dedicated Purchase Plugins

Events Booking also includes **Events Booking - Google Analytics Purchase** and **Events Booking - Meta Pixel Purchase**, enabled under **System -> Plugins**. These provide their own purchase code instead of requiring you to construct it in **Conversion Tracking Code**.

- For Google Analytics, configure **Load GA4 Google tag** and **Measurement ID**. If the Google tag is already loaded on your site, set **Load GA4 Google tag** to **No**. This plugin emits its purchase code on the completion page for **Paid**, fully paid registrations with a positive calculated value; it skips deposit payments.
- For Meta Pixel, configure **Load Pixel's base code** and **Pixel ID**. Set the loading option to **No** if your site already initializes the pixel. The plugin sends its purchase event on the completion page once per visitor session for each registration, including bookings that are still **Pending**; do not treat that event as verified payment.

Avoid recording the same purchase through both custom code and a dedicated plugin. Coordinate tracking with your site's consent controls.

## Check the Result

Test online and offline bookings separately, including delayed payment notifications. If you offer deposits or shopping cart checkout, check the amount and event data for those workflows too.

Verify that the base tracking library is available, placeholders have been replaced, and the browser console has no JavaScript errors. Refreshing or revisiting the completion page can affect tracking counts; check your chosen integration's duplicate handling. Customers who never return from the payment provider may not trigger browser-based completion-page tracking.
