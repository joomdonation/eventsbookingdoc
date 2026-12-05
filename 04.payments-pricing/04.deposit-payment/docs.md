---
title: 'Deposit Payment'
published: true
media_order: 'deposit_payment.png,make_payment_from_registration_history.png,event-deposit-settings.png,eb-enable-deposit-payment-reminder.png'
routes:
    default: "/payments-pricing/deposit-payment"
    aliases:
        - "/basic-setup/deposit-payment"
taxonomy:
    category: [docs]
---

Deposit payments let customers reserve a place by paying part of the registration cost now and the remaining balance later. A deposit is a partial payment of the booking total, not a separate fee.

## Configure an Event

1. Go to **Events Booking -> Configuration** and set **Activate Deposit Feature** to **Yes**.
2. Edit the event. On **Basic Information**, enter **Deposit Amount** and choose **%** for a percentage or the currency symbol for a fixed deposit.
3. For a fixed amount, open **Options** and set **Deposit Amount Apply For** to **Each Member** or **Each Registration**.
4. Back on **Basic Information**, optionally set **Deposit Until Date**. After that deadline, new bookings must pay in full. Leave it empty to keep the deposit option available.
5. Save and open the frontend registration form.

![Event deposit settings](event-deposit-settings.png)

For example, a 25% deposit on a $200 final registration amount is $50, leaving $150 due. A fixed per-person deposit increases with the number of registrants. Check the result with group pricing, custom fees, discounts, and [tax](/payments-pricing/tax).

In Configuration, leave **Enable Full Payment** set to **Yes** (the default) to let customers choose **Full Payment** or **Deposit Payment** under **Payment Type**. Set it to **No** to offer only the deposit while the deposit option is available. **Default Payment Type** controls the initial selection. Waiting list forms do not collect a deposit.

![Deposit selection](deposit_payment.png)

In shopping cart checkout, deposit eligibility is checked for each event. If the customer chooses deposit payment, an event without an available deposit option is charged in full. Fixed deposits in the cart are calculated per event quantity; check this separately from a fixed whole-group deposit in normal group registration.

## Collect the Remaining Balance

Choose the payment methods that suit your process:

- **Online through Registration History:** customers with accounts can log in and click **Make Payment** for an eligible booking.
- **Online through an email link:** add `[DEPOSIT_PAYMENT_LINK]` to **User Email Body** and **User Email Body (Offline Payment)** in **Events Booking -> Setup -> Emails & Messages**, or the corresponding event **Messages** overrides. Review cart confirmation messages if applicable.
- **In person or by bank transfer:** after receiving the balance, open the booking under **Events Booking -> Registrants -> Registrants** and set **Payment Status** to **Full Payment**.

![Make Payment in Registration History](make_payment_from_registration_history.png)

Do not confuse **Payment Status**, which distinguishes a deposit from full payment, with the registration's approval status. A registration can be approved while still having a remaining balance.

Review the **Remaining Payment** messages in **Events Booking -> Setup -> Emails & Messages** to customize the balance payment form, completion message, and emails.

## Remind Customers About the Balance

Create an [Events Booking - Deposit Payment Reminder](/scheduled-tasks/deposit-payment-reminder) scheduled task to remind customers before the event. Review **Deposit Payment Reminder Email Subject** and **Deposit Payment Reminder Email Body**, including the payment link.

This is separate from the ordinary event [email reminders](/emails-messages/email-reminders). The initial deposit deadline controls whether new bookings may use a deposit; it does not collect existing balances automatically.

## Check the Setup

Complete a test deposit payment and inspect the deposit, total, remaining amount, and status in Registrants management. Follow the balance payment link and verify the completed balance payment. Test guest, group, and cart bookings where offered, and verify that the deposit option disappears after **Deposit Until Date**.
