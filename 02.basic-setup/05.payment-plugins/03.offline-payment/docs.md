---
title: 'Offline Payment'
media_order: 'os_eb_offline1.zip,os_eb_offline2.zip,os_eb_offline3.zip,os_eb_offline4.zip,os_eb_offline5.zip,os_eb_offline6.zip'
visible: true
---

The included **Offline Payment** plugin lets registrants pay after registering, for example by bank transfer or in cash. Events Booking does not collect or verify this payment through an online provider; your team handles it.

## Configure Offline Payment

Under **Events Booking -> Setup -> Payment Plugins**, open **os_offline**. Use a **Title** such as **Bank Transfer** or **Pay at the Venue**, and choose **Registration Status**:

| Option | Result |
| --- | --- |
| **Pending** | The registration remains Pending until you confirm payment. |
| **Paid** | The registration is approved immediately. This does not verify that you have received payment. |

Choose **Pending** if you want to confirm payment before approving a registration. Choose **Paid** only if you want registrations approved immediately without waiting for payment.

Set **Access** (**Public** includes guests), set **Published** to **Yes**, and save. For icons and fees, see [Common Plugin Parameters](/basic-setup/payment-plugins#common-plugin-parameters).

A Pending offline registration takes a place in the event while it waits for payment.

## Add Payment Instructions

For Pending registrations, add instructions telling registrants how to pay and which reference to include. For a bank transfer, include the account details, payment reference, and any payment deadline you want to communicate.

Go to **Events Booking -> Setup -> Emails & Messages** and update:

| Setting | Purpose |
| --- | --- |
| **User Email Body (Offline Payment)** | Instructions sent in the initial email for a pending offline registration. |
| **Thank You Message (Offline)** | Instructions displayed after a pending offline registration is submitted. |

The email setting is in **Registration Email Messages**; the thank-you setting is in **Form Messages**. Check any event or main category message overrides if your global instructions are not displayed. Registrations immediately marked Paid use the normal registration email and thank-you message rather than the pending offline payment messages.

## Confirm Payment and Check the Setup

Make a test registration using Offline Payment. Check the instructions on the thank-you page and in the email, and confirm that the status matches **Registration Status**.

After receiving payment, go to **Events Booking -> Registrants**, open the registration, change **Status** from **Pending** to **Paid**, and save. Events Booking then sends the registrant the registration approval email.

### Additional Offline Payment Plugins

Events Booking includes one offline method. You can [duplicate it](/basic-setup/payment-plugins#duplicate-a-payment-plugin), give each copy a distinct title, and configure each method separately.

Each additional offline method can have its own instructions. After publishing it, open **Events Booking -> Setup -> Emails & Messages**, where you will find a user email body and a thank-you message named after that method. When filled in, they are used for that method instead of the general offline messages, including event and category overrides. If left empty, the general offline messages apply.

The additional plugin packages below remain available if you need to install separate methods:

- [os_eb_offline1.zip](os_eb_offline1.zip)
- [os_eb_offline2.zip](os_eb_offline2.zip)
- [os_eb_offline3.zip](os_eb_offline3.zip)
- [os_eb_offline4.zip](os_eb_offline4.zip)
- [os_eb_offline5.zip](os_eb_offline5.zip)
- [os_eb_offline6.zip](os_eb_offline6.zip)
