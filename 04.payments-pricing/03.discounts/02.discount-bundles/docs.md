---
title: 'Discount Bundle'
media_order: 'new-discount-bundle.png,discount-bundle-cart.png,emails-messages.png'

routes:
    default: "/payments-pricing/discounts/discount-bundles"
    aliases:
        - "/basic-setup/discount-bundles"
taxonomy:
    category: [docs]
---

Discount bundles apply a discount automatically when a customer books a specified set of events. For example, offer $20 off to someone attending all three workshops in a series. Unlike [coupons](/payments-pricing/discounts/coupons), the customer does not enter a code.

You can also discount a shopping cart containing a minimum number of different events, without specifying which events they must be.

## Create a Bundle for Specific Events

1. Go to **Events Booking -> Setup -> Discount Bundles**.
2. Click **New** and enter a descriptive **Title**, such as **Three-workshop series**.
3. Enter **Discount Amount**. With individual/group registration, this is a fixed amount. In shopping cart mode, choose the currency symbol for a fixed amount or **%** for a percentage.
4. In **Event**, select every event the customer must book. In shopping cart mode, leave **Number Events** empty or 0 for this type of bundle.
5. Leave **Times** blank or 0 for unlimited use, or enter a maximum number of uses across all customers. **Times Used** shows the recorded usage.
6. Optionally set **From Date** and **To Date** to limit when the discount is available. Leave them empty for no date restriction.
7. Set **Published** to **Yes** and click **Save & Close**.

![New discount bundle](new-discount-bundle.png)

## How Customers Qualify

- **Individual and group registration:** the customer must log in. Events Booking checks registrations associated with that account and applies the discount to the qualifying registration that completes the bundle. Earlier registrations are not repriced.
- **Shopping cart:** guests qualify by placing all required events in one checkout. For logged-in customers, Events Booking checks both the cart and earlier registrations associated with the account.
- Earlier registrations count when their status is **Paid**, or **Pending** with an offline payment method. Cancelled registrations and waiting list entries do not qualify.

**Times Used** increases when a registration or checkout receiving the discount is saved, even if payment is not yet complete. It does not go down automatically if that booking is cancelled or never paid, so review it for limited offers.

The requirement concerns different events, not the number of people booked for one event. Several matching event-specific bundles can contribute discounts. Avoid overlapping promotions unless you intend to combine them, and test the final total with any member discounts, early bird discounts, and coupons you also offer. See [Tax](/payments-pricing/tax) for tax calculation settings.

## Discount by Number of Events in the Cart

This option requires **Activate Shopping Cart** in Configuration.

Create a bundle with **Number Events** set to the minimum number of different events in the cart and leave **Event** empty. For example, set **Number Events** to **2**, **Discount Amount** to **10**, and select the currency symbol to offer $10 off a cart containing at least two events. Increasing the quantity for one event does not satisfy this requirement.

![Discount by cart event count](discount-bundle-cart.png)

When a cart qualifies for a number-of-events rule, Events Booking uses one matching rule and does not also apply the event-specific bundles. It selects the rule with the highest numeric **Discount Amount**; it does not compare the calculated savings of percentage and fixed discounts. Use a consistent discount type for competing rules.

## Check the Discount

Test a cart or logged-in account that has not met the requirement, then add the final required event. Check that the expected discount appears. For individual/group registration, use the same account for the earlier qualifying bookings. Also test validity dates, usage limits, and any overlapping promotions before publishing them.
