---
title: 'Emails Restriction'

media_order: emails_restriction.png
published: true
routes:
    default: "/features/privacy-registration-protection/emails-restriction"
    aliases:
        - "/plugins/emails-restriction"
taxonomy:
    category: [docs]
---

Use **Events Booking - Emails Restriction** to **block** registrations from particular email addresses or domains, for all events.

## Set Up

1. Go to **System -> Plugins** and open **Events Booking - Emails Restriction**.
2. In **Restricted Emails**, add a row for each **Email/Pattern**.
3. Enable the plugin and save.

![emails_restriction](emails_restriction.png "emails_restriction")

Matching ignores upper and lower case. `*` stands for any text.

| Email/Pattern | Blocked | Allowed |
| --- | --- | --- |
| `john@example.com` | `john@example.com` | `jane@example.com` |
| `*@example.com` | Any address at `example.com` | `john@example.org`, `john@mail.example.com` |
| `spam*@*` | `spam123@site.com` | `john@site.com` |

This is a block list. It does not limit registration to the listed addresses.

## What Is Checked

The email address of the person registering is checked when an individual or group registration form is submitted, and at shopping cart checkout. Email addresses of group members are not checked. A blocked visitor sees a message that registration with this email address is not allowed.

Test with one blocked and one allowed address.
