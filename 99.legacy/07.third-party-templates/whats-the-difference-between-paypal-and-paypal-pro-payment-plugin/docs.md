---
title: 'What''s the difference between PayPal and PayPal Pro payment plugin'

routes:
    default: "/third-party-templates/whats-the-difference-between-paypal-and-paypal-pro-payment-plugin"
visible: false
searchable: false
taxonomy: {}
---

PayPal and PayPal Pro are separate payment integrations. They handle checkout in different ways.

1. os_paypal is included with Events Booking and uses PayPal Website Payment Standard. PayPal handles the entire payment after redirecting the registrant to its website.
2. With os_paypal_pro (EB PayPal Pro), registrants enter their credit card information directly on your site, which simplifies checkout.
- PayPal Pro is only available in some countries like US, UK, Canada, Australia, so you can only use PayPal Pro if you are from one of the above countries
- PayPal charges you monthly fee (30$ / month if I remember correctly) if you want to use PayPal Pro
- With PayPal Pro, customers enter credit card details directly on your site. Use an SSL certificate to encrypt those details when they are sent.
