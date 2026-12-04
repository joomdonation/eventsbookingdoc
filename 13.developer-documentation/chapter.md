---
title: 'Developer Documentation'
taxonomy:
    category:
        - docs
---

# Developer Documentation

Choose the smallest extension point that fits your change. Start with configuration and translation options for wording or display choices, use layout overrides for HTML changes, and use plugin events for integrations. Class/helper overrides are available when you need a change that those options cannot provide.

- [Customize Layouts](/developer-documentation/customize-layout) - Change CSS and page/email layouts while keeping custom files separate from the supplied files.
- [Develop Events Booking Plugin](/developer-documentation/dev-plugin) - Build a Joomla event subscriber and work with event and registration contexts.
- [Develop Payment Plugin](/developer-documentation/dev-payment-plugin) - Understand payment installation, processing, notifications, and the successful-payment workflow.
- [Code Customization (Override)](/developer-documentation/code-customization-override) - Override supported helper calls or factory-created controllers, models, and views.

Examples target Events Booking 5.12.0. Verify the installed signatures and dispatch points before adapting them. Test custom code on a development site and review it after extension updates; keeping a customization outside the supplied file does not remove the need for compatibility checks.
