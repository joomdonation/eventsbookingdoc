---
title: 'Auto Membership'
media_order: auto_membership.png
visible: true
published: true
routes:
    default: "/integrations/auto-membership"
    aliases:
        - "/plugins/auto-membership"
taxonomy:
    category: [docs]
---

Use **Events Booking - Auto Membership** to subscribe a registrant to plans in **Membership Pro** when they register for your event, for example to include a year's membership in a conference fee.

## Requirements

- **Membership Pro** is installed and enabled, with published subscription plans.
- The registration is linked to a Joomla user account (signed in, or created during registration).
- Registration fields are mapped to Membership Pro fields. Enable **Events Booking - Membership Pro**, then set **Field Mapping** on your custom fields. See [Synchronize Profile Data](/features/users-access/synchronize-profile-data#membership-pro). If no field is mapped, no subscription is created.

## Set Up

1. Go to **System -> Plugins** and enable **Events Booking - Auto Membership**.
2. Add or edit an event, open the **Auto Membership Settings** tab, and select the **Subscription Plans**.
3. Save.

![auto_membership](auto_membership.png "auto_membership")

**Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## What Happens

The subscriptions are created when the registration is **paid**, including free registrations with paid status and registrations later marked as paid. Only the person completing the registration is subscribed, not group members. With the shopping cart, the plans of all events in the cart are included.

Cancelling the event registration does not cancel the membership. Errors during subscription are not shown, so complete a test registration and confirm the new subscription in Membership Pro.
