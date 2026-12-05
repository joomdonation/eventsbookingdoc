---
title: 'User - Events Booking'
media_order: user-events-booking.png
routes:
    default: "/features/users-access/user-events-booking"
    aliases:
        - "/plugins/user-events-booking"
taxonomy:
    category: [docs]
---

The **User - Events Booking** plugin acts when a Joomla user account changes: it can delete the user's events and registrations when the account is deleted, and copy profile changes to registration records.

1. Go to **System -> Plugins** and open **User - Events Booking**.
2. Choose the settings below, enable the plugin, and save.

| Setting | Default | Purpose |
| --- | --- | --- |
| **Delete user's events** | No | Delete the events created by a user, including their child events, when the account is deleted. |
| **Delete user's registrations** | No | Delete the user's registrations, including related group member records, when the account is deleted. |
| **Synchronize Data** | No | Update the user's registration records when their profile changes. Choose **Yes** or **Only To Registrations Of Upcoming Events**. |

![user-events-booking](user-events-booking.png "user-events-booking")

**Deletion is permanent.** It applies whether an administrator or the user removes the account. Back up your database and test on a copy of the site first. It may form part of a [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation) data removal process, but does not by itself make a site compliant. Deleting an event this way also differs from deleting it in Events Booking, so check what happens to other people's registrations for that event.

## Profile Synchronization

Data flows **from the user profile to registrations**. It requires:

- The **Events Booking - Userprofile** plugin to be enabled, and your custom fields mapped to Joomla user fields with **Field Mapping**. See [Synchronize Profile Data](/features/users-access/synchronize-profile-data).
- An existing user's profile to be saved through Joomla's user forms.

The email address and mapped fields are updated on the user's paid and offline payment registrations (not on group member records).
