---
title: Cart
visible: true
routes:
    default: "/modules/cart"
taxonomy:
    category: [docs]
---

The **Events Booking - Cart Module** shows visitors which events are in their shopping cart, and takes them to checkout. Use it if your site registers visitors through the shopping cart.

## Set Up the Module

1. Enable **Activate Shopping Cart** in Events Booking Configuration. This changes how registration works on your site, so read [Events: Basic Concept](/basic-setup/events/basic-concept) first.
2. [Create the module](/modules#create-module) **Events Booking - Cart Module**, and publish it on the pages where visitors browse events.
3. On the frontend, add an event to the cart and check that it appears in the module.

## What Visitors See

- For each event in the cart: its title, linked to the event, the quantity, and the rate if the event is not free. The rate is discounted if **Show Discounted Price** is enabled in Configuration.
- A **Checkout** button.
- A message that the cart is empty, when nothing has been added yet.

The module updates itself when the contents of the cart change, without reloading the page. It does not show a total amount.

## Settings

If your site has a menu item for the shopping cart page, the module uses it for its links. Otherwise it uses the **Fallback Menu Item** which you select, or the default one. You can also use **Show On Pages**, for example to hide the module during checkout. See [Shared Settings](/modules#common-settings).

>>> Publish only one Cart module on any one page. Select **No caching** on its **Advanced** tab, because the content is different for each visitor.
