---
title: 'Stripe vs Stripe Checkout'
visible: true
---

## The difference:

- **EB Stripe** presents the card-entry form on your site.
- **EB Stripe Checkout** redirects the registrant to a Stripe-hosted checkout page.

These describe the Events Booking plugins, not every checkout mode offered by Stripe's platform.

## Which one to use

Choose the checkout experience your site needs, then confirm that your installed plugin version supports your payment and authentication requirements. Do not assume that an on-site card form cannot support Strong Customer Authentication (SCA), or that a plugin name alone establishes compatibility.

Stripe documents authentication-capable flows through its [Payment Intents API](https://docs.stripe.com/payments/payment-intents) and [Checkout](https://docs.stripe.com/payments/checkout). The integration used by your particular plugin version determines its capabilities. If you are unsure which version to use, contact us before switching an existing payment setup.

Follow the [EB Stripe guide](/basic-setup/payment-plugins/stripe) or [EB Stripe Checkout guide](/basic-setup/payment-plugins/stripe-checkout). Test a successful payment, any required authentication, a cancelled payment, and the final Events Booking registration status. For Checkout, include the required webhook configuration in that test.
