---
title: 'Credit-card payment option is not available on PayPal'
visible: true
---

For the **os_paypal** payment method, Events Booking redirects the customer to PayPal. PayPal decides whether to offer guest card checkout on that payment page.

## Check the PayPal Account

Confirm the receiving email address and review PayPal's [guest checkout requirements and settings](https://www.paypal.com/us/cshelp/article/how-do-i-accept-cards-with-checkout-using-the-guest-checkout-option--help307). Where available, the setting is under **Account Settings -> Website payments -> Website preferences -> PayPal account optional**.

Guest card checkout is not guaranteed for every buyer. PayPal can vary the offered experience based on account, location, purchase history and other risk checks. A private browser window can help compare the experience, but clearing cookies does not guarantee that PayPal will offer a card button.

## If the Option Is Still Missing

Ask PayPal to review guest checkout eligibility for the receiving account and the transaction. Explain that **os_paypal** uses **PayPal Payments Standard**. Provide the buyer's country and the observed screen without sharing full card details.

If you use another PayPal plugin, follow that plugin's [setup guide](/basic-setup/payment-plugins); its checkout experience can differ.
