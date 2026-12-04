---
title: 'Registration status is Pending after making payment'
visible: true
---

A customer returning from PayPal does not by itself confirm payment to Events Booking. For **os_paypal**, the site also needs to receive and verify PayPal's payment notification before the registration becomes **Paid**.

## Check the Payment and Plugin

1. Confirm the transaction's status in the receiving PayPal account. Record its transaction ID and compare it with the registration.
2. Under **Events Booking -> Setup -> Payment Plugins -> os_paypal**, check **Environment** and the corresponding **PayPal Email** or **Sandbox PayPal Email**. Test and live accounts must match the chosen environment. Also review an event-specific PayPal recipient if one is configured.
3. Confirm that PayPal can reach the callback URL on your site. Localhost, password protection, maintenance/offline responses, a firewall or a server error can block notifications. Make the callback accessible without weakening unrelated site protections.

## Check Notifications

Events Booking supplies a notification URL for each payment. Review the transaction's IPN delivery history in PayPal and compare its destination and response with the plugin's callback. Follow PayPal's [IPN listener setup reference](https://developer.paypal.com/api/nvp-soap/ipn/IPNSetup) if notification settings need attention; the site homepage is not a replacement listener URL.

If support requests diagnostic logging, enable **Enable Log** in the PayPal plugin, reproduce the problem and then disable it again. Supply the registration ID, transaction ID, environment and any callback/server error through a private ticket.

Do not mark a registration Paid solely because the customer reached the completion page. Verify receipt of payment first. Other gateways have their own notification or webhook setup; see [Payment Plugins](/basic-setup/payment-plugins).
