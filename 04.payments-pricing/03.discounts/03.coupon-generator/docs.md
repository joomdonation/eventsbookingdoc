---
title: 'Coupon Generator'
media_order: coupon-generator.png
routes:
    default: "/payments-pricing/discounts/coupon-generator"
    aliases:
        - "/plugins/coupon-generator"
taxonomy:
    category: [docs]
---

Use **Events Booking - Auto Coupon Generation** to give registrants a new coupon code which they can use on a later registration, for example 10% off the next workshop.

## Enable And Configure

1. Go to **System -> Plugins** and enable **Events Booking - Auto Coupon Generation**.
2. Add or edit an event and open the **Coupons Generator** tab.
3. Enter a **Discount** and save. No coupon is generated for an event with an empty discount.

![Coupon generator](coupon-generator.png)

| Setting | Purpose |
| --- | --- |
| **Discount** | Amount, with a type: percentage, a fixed amount in your currency, or **Voucher**. |
| **Category IDs** | Limit use to these categories (comma separated). |
| **Event IDs** | Limit use to these events (comma separated). Empty means no event restriction. |
| **Times** | Number of times the code can be used. Default 1; 0 means unlimited. |
| **Valid From Date** / **Valid To Date** | Period in which the code can be used. |
| **Apply To** | **Each Member** or **Each Registration** (default). |
| **Enable Coupon On** | **Both**, individual registration, or group registration. |
| **Min Number Registrants** / **Max Number Registrants** | Limit use by registration size. |

The last four settings are not available when the shopping cart is enabled. The plugin setting **Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## Sending The Code

The code is generated once a registration is **paid**, including free registrations with paid status and pending registrations later marked as paid.

The code is included in the `[REGISTRATION_DETAIL]` tag, and you can also show it with `[AUTO_COUPON_CODE]`. In shopping cart emails, `[AUTO_COUPON_CODES]` lists all codes generated for the cart. Make sure one of these tags is in the email sent after payment.

If the registrant had a user account, only that account can use the code. A code generated for a guest can be used by anyone who has it. Cancelling the original registration does not unpublish the coupon; manage it under **Events Booking -> Coupons**.

See [Coupons](/payments-pricing/discounts/coupons) for general coupon behaviour.
