---
title: 'Develop payment plugin'
taxonomy:
    category:
        - docs
---

A payment plugin connects Events Booking to a payment gateway. It receives the saved registration and calculated payment data, starts the payment, and handles the gateway's confirmation. This page describes the Events Booking side of that integration; implement the gateway-specific requests and verification according to the provider's current API documentation.

Payment plugins are installed through **Events Booking -> Payment Plugins**, rather than Joomla's plugin installer. For administrator setup, see [Payment Plugins](/basic-setup/payment-plugins).

## Redirect base payment plugin

With a redirect-based integration, the registrant completes payment on the gateway's website or hosted checkout page. A typical flow is:

1. Events Booking stores the registration and calls `processPayment($row, $data)` on the selected payment plugin.
2. The plugin creates the gateway payment request and redirects the registrant to checkout.
3. The gateway sends a notification or provides a payment result that the plugin verifies through its API.
4. After verifying a successful payment, the plugin calls the Events Booking payment-success handler.

The customer's browser returning to a completion page is not proof of payment. Verify the provider's response before updating the registration.

The [redirect payment-plugin skeleton](https://github.com/joomdonation/os_eb_redirect) illustrates the general structure. For the current Events Booking API, compare it with the installed files `components/com_eventbooking/payments/os_paypal.php` and `os_paypal.xml`. Use the current methods below when adapting an older skeleton, especially for callbacks, registrant loading, and duplicate-notification handling.

## Credit card base payment plugin

An on-site integration lets the registrant enter payment details within the registration workflow. Follow the provider's requirements for its SDK, tokenization, authentication, and payment verification. The checkout design and supported payment methods depend on that provider.

The [credit-card payment-plugin skeleton](https://github.com/joomdonation/os_eb_creditcard) is an additional starting point. In the installed extension, `components/com_eventbooking/payments/os_authnet.php` demonstrates a plugin extending `RADPaymentOmnipay`; the shared implementation is under `administrator/components/com_eventbooking/libraries/rad/payment`.

Choose the base class that fits your implementation. `RADPayment` defines the basic contract; `RADPaymentOmnipay` adds the extension's Omnipay-based integration. A skeleton is not a complete integration for an arbitrary gateway.

## Package structure

Use a unique element name, for example `os_example`. A basic package contains:

| File | Purpose |
| --- | --- |
| `os_example.xml` | Payment-plugin metadata, configurable parameters, and the list of files/folders to install |
| `os_example.php` | Class `os_example`, extending the selected payment base class |
| An optional library folder | Gateway SDK or additional implementation files, declared in the XML |

The payment-plugin XML uses an `<install>` root, as the bundled payment XML files do. This differs from a Joomla plugin's `<extension>` manifest. The `<name>`, PHP filename, and class name must identify the same payment plugin. Declare gateway credentials and environment options in `<config><fields name="params">`, and declare package files in `<files>`.

ZIP the package contents, install the ZIP through **Events Booking -> Payment Plugins**, then edit and publish the installed payment plugin. Its files are installed under `components/com_eventbooking/payments`.

## Main API

### Constructor and parameters

The base constructor receives a `Joomla\Registry\Registry` containing the plugin parameters, plus an optional configuration array. Call `parent::__construct($params, $config)` when implementing a constructor. Use your own parameter names consistently in PHP and XML, including separate sandbox/live credentials where the provider requires them.

Events Booking can create copies of a payment plugin with different settings. Use `$this->getName()` when identifying the configured payment method, rather than hard-coding the PHP class name. A copy can use the original class while having a different payment-method name.

### processPayment

Implement `public function processPayment($row, $data)`.

| Input | Meaning |
| --- | --- |
| `$row` | The saved `EventbookingTableRegistrant` being processed |
| `$data['amount']` | Calculated amount to charge for this payment |
| `$data['currency']` | Payment currency |
| `$data['item_name']` | Payment description |

Use the supplied payment amount rather than recalculating it from the event's price or assuming it always equals `$row->amount`. Deposit and balance-payment workflows can charge a different amount from the registration's total.

For a form-post redirect, `RADPayment` provides `setParameter()` and `renderRedirectForm()`. For an API-created checkout session, use the gateway SDK/API to create the session and redirect to its verified checkout URL.

### Return, cancellation, and notification URLs

Within a payment-plugin method, the shared helpers generate the Events Booking URLs:

```php
$Itemid = \Joomla\CMS\Factory::getApplication()->getInput()->getInt('Itemid', 0);

$notifyUrl = $this->getPaymentNotifyUrl($row);
$returnUrl = $this->getPaymentCompleteUrl($row, $Itemid, true);
$cancelUrl = $this->getPaymentCancelUrl($row, $Itemid, true);
```

The standard notification URL has this form:

```text
https://YOUR_SITE/index.php?option=com_eventbooking&task=payment_confirm&payment_method=os_example
```

Use `payment_method`, not `name`, for this callback parameter. Prefer `getPaymentNotifyUrl()` so that a copied payment method keeps its own name. The `payment_confirm` task loads the selected method and calls its `verifyPayment()` method.

Some integrations need a separate browser-return verification step or provider-specific webhook endpoint. Match that flow to the provider's requirements; returning directly to `$returnUrl` must not substitute for verifying payment.

### Verify and complete a payment

Implement the provider-specific verification in `verifyPayment()` or the applicable SDK/base-class callback. The bundled PayPal plugin demonstrates this sequence:

1. Verify the notification with the gateway.
2. Load the related registrant using the payment base class's `getRegistrantTable()` and confirm that it exists.
3. Check whether payment was already processed, using `transactionProcessed()` together with any provider-specific transaction checks your integration needs.
4. Verify the successful transaction state, merchant/receiver, currency, and amount against the expected payment.
5. Call `$this->onPaymentSuccess($row, $transactionId)` only after verification succeeds.

The shared success handler updates payment/registration data, synchronizes group records where applicable, triggers the appropriate success event, and sends the corresponding emails. It also distinguishes registration payment from deposit-balance processing. Reuse it instead of duplicating those operations in your gateway class.

Use `$row->payment_amount` and `$row->payment_currency` when validating the expected payment, as the bundled PayPal verification does. Apply the provider's amount representation and rounding rules. Do not treat an already **Paid** registration alone as a reason to reject a legitimate outstanding deposit payment; check the payment stage and the shared handler's current behavior.

## Test your integration

Use the provider's sandbox and a test site before live payments. Verify at least:

- Successful, declined, and cancelled payments.
- A valid notification arriving before or after the browser returns, repeated notifications, and invalid notifications.
- The expected amount and currency, including taxes, discounts, and payment processing fees used on the site.
- Individual, group, and cart registrations supported by your integration.
- Initial deposits and balance payments if you support deposits.
- A copied payment plugin using separate settings and its own callback name.

Check the saved registration status, transaction ID, resulting emails, and related records. Test refunds separately if your plugin implements them. Keep sandbox and live configuration instructions with the payment plugin so administrators can set up both environments correctly.
