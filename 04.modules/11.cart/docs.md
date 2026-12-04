---
title: Cart
visible: true
---

**Events Booking - Cart Module** shows the events currently selected by a visitor, including quantities, and provides a **Checkout** button. Use it beside event lists so visitors can review their selections while booking several events.

## Before You Start

Enable **Activate Shopping Cart** in **Events Booking -> Configuration** and configure your events for the shopping-cart registration workflow. See [Events: Basic Concept](/basic-setup/events/basic-concept) before switching an existing site to that workflow.

The module displays the cart; publishing it does not enable shopping-cart registration by itself.

## Publish the Module

1. Create a site module of type **Events Booking - Cart Module**.
2. Choose a position visible beside your event pages and set its publication, access and menu assignment. See [Publish a Module](/modules#publish-a-module).
3. Leave **Fallback Menu Item** at **Use Default**, or select the Events Booking menu context to use when an appropriate cart-registration menu item is not found.
4. Save the module.

If a menu item links directly to the cart registration form, the module uses that menu item for checkout before its fallback selection. Check which template and module assignments apply on the resulting checkout page.

## Check the Result

From a visitor session, add an event to the cart and check that its title and quantity appear. Add a second event, then choose **Checkout** and confirm that both selections are included. When the cart has no events, the module displays its empty-cart message.

The displayed event rate is a summary; review the complete registration amount at checkout, including applicable attendee options, discounts, tax and payment fees. Test again after changing the registration workflow or the menu context.
