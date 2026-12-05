---
title: 'Auto Group Members'
visible: true
published: true
media_order: auto_group_members.png
routes:
    default: "/features/registration-options/auto-group-members"
    aliases:
        - "/plugins/auto-group-members"
taxonomy:
    category: [docs]
---

Use **Events Booking - Auto Group Members Generator** to create a member record for each place without asking for each person's details. This is useful with [Tickets PDF](/features/tickets-attendance-documents/tickets-pdf) when every attendee needs a separate ticket.

## Requirements

- Member information collection must be **off** for the event. For an event with ticket types, its **Collect Members Information** setting must be **No**.
- The shopping cart is not supported; the tab is hidden when it is enabled.

## Set Up

1. Go to **System -> Plugins** and enable **Events Booking - Auto Group Members Generator**.
2. Add or edit an event, open the **Auto Group Members Settings** tab, and set **Auto Generate Group Members** to **Yes**.
3. Save. Set this on each event which needs it.

![auto_group_members](auto_group_members.png "auto_group_members")

**Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## What Is Generated

Records are generated when a registration is submitted **on the frontend**:

- **Group registration:** one member record for each registrant in the group.
- **Event with ticket types:** one record for each ticket bought. **Weight** does not multiply the records.
- An individual registration for an event without ticket types gets no member records.

Each generated record copies the contact details, such as the name and email, of the person registering, so the tickets are not personalised with different attendee names. Registrations added in the administrator area are not processed.

Make a test group registration and check the member records and tickets in registrants management.
