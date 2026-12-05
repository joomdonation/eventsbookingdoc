---
title: 'Discount Bundle'
media_order: 'new-discount-bundle.png,discount-bundle-cart.png,emails-messages.png'
taxonomy:
    category:
        - docs
---

Discount bundles apply a discount automatically when a customer books a specified set of events. For example, offer $20 off to someone attending all three workshops in a series. Unlike [coupons](/basic-setup/coupons), the customer does not enter a code.

You can also discount a shopping cart containing a minimum number of different events, without specifying which events they must be.

## Create a Bundle for Specific Events

1. Go to **Events Booking -> Setup -> Discount Bundles** and click **New**.
2. Enter a descriptive **Title**, such as **Three-workshop series**.
3. Enter **Discount Amount**. With individual/group registration, this is a fixed amount. In shopping cart mode, choose the currency symbol for a fixed amount or **%** for a percentage. A percentage is calculated on the cart as a whole, including events that are not part of the bundle.
4. In **Event**, select every event the customer must book. In shopping cart mode, also leave **Number Events** empty or **0** for this type of bundle; the field is not shown otherwise.
5. Leave **Times** blank or enter **0** for unlimited use, or enter a maximum number of uses across all customers. This is not a per-customer limit. **Times Used** shows the recorded usage.
6. Optionally set **From Date** and **To Date** to limit when the discount is available during registration, rather than which event dates qualify. Leave them empty for no date restriction. If **To Date** is saved with a time of **00:00**, the discount ends at the start of that day.
7. Set **Published** to **Yes** and click **Save & Close**.

![New discount bundle](new-discount-bundle.png)

## How Customers Qualify

- **Individual and group registration:** the customer must log in. Events Booking combines earlier registrations associated with that account with the event being booked to check whether all required events are covered. The discount applies to the current booking; earlier registrations are not repriced. For group registration, the fixed amount is deducted once from the booking total, regardless of group size.
- **Shopping cart:** guests qualify by placing all required events in one checkout. For logged-in customers, Events Booking checks both the cart and earlier registrations associated with the account.
- Earlier registrations count when their status is **Paid**, or **Pending** with an offline payment method. Cancelled registrations and waiting list entries do not qualify.

**Times Used** increases when a registration or checkout receiving the discount is saved, even if payment is not yet complete. It does not go down automatically if that booking is cancelled or never paid, so review it for limited offers.

The requirement concerns different events, not the number of people booked for one event. Several matching event-specific bundles can contribute discounts. Avoid overlapping promotions unless you intend to combine them, and test the final total with any member discounts, early bird discounts, and coupons you also offer. See [Tax](/basic-setup/tax-rules) for tax calculation settings.

## Discount by Number of Events in the Cart

This option requires **Activate Shopping Cart** in Configuration.

**Number Events counts different events in the current cart.** Each event counts once, regardless of its quantity:

| Cart contents | Number of events counted |
| --- | --- |
| Event A, quantity **2** | **1** |
| Event A, quantity **1**, and Event B, quantity **1** | **2** |
| Event A, quantity **3**, and Event B, quantity **2** | **2** |

Earlier registrations do not count toward this minimum, even for logged-in customers.

Create a bundle with **Number Events** set to the minimum count and leave **Event** empty. For example, set **Number Events** to **2**, **Discount Amount** to **10**, and select the currency symbol to offer $10 off a cart containing at least two different events.

![Discount by cart event count](discount-bundle-cart.png)

When a cart qualifies for a number-of-events rule, Events Booking uses one matching rule and does not also apply the event-specific bundles. It selects the rule with the highest numeric **Discount Amount**; it does not compare the calculated savings of percentage and fixed discounts. Use a consistent discount type for competing rules.