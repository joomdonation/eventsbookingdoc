---
title: 'Group Member Account'
published: true
routes:
    default: "/features/users-access/group-member-account"
    aliases:
        - "/plugins/group-member-account"
taxonomy:
    category: [docs]
---

With **User Registration Integration**, a group registration can create an account for the person completing the billing information. Enable **Events Booking - Group Member Account** if each group member also needs their own account, for example to access member-only course material.

## Requirements

- **User Registration Integration** is enabled globally or for the event.
- The registration is a **group registration** which collects member information. The plugin does not create accounts for shopping cart registrations or events with ticket types.
- The group member form collects **email**. Members without a valid email address get no account.

## Account Data

| Account data | Source |
| --- | --- |
| Username | A custom field named **username**, if you created one with **Display In** set to **Group Member Form**. Otherwise the email address. |
| Name | **first_name** and **last_name**. If both are empty, the username. |
| Email | **email** |
| Password | Controlled by the **Password Data** plugin parameter. |

**Password Data** choices:

- **Random** (default): a random password. Members can use Joomla's password reset to set their own.
- **Manually**: use a custom field named **password**, with **Display In** set to **Group Member Form**. Make it required; if it is empty, the email address is used as the password.
- **Username**: the username is the password.
- **Email**: listed in the settings, but in the current version it behaves like **Username**.

Passwords which equal a username or email address are easy to guess. Prefer **Random**.

## Set Up

1. Create the custom fields you need.
2. Go to **System -> Plugins**, open **Events Booking - Group Member Account**, choose **Password Data**, and enable it.

## When Accounts Are Created

Accounts are created after successful payment, or immediately when the group registration uses offline payment (including waiting list registrations). They are created through Joomla's user registration, so your account activation and notification settings apply.

If an account already exists with the same username **or** email address, no new account is created; the member record is linked to the existing account. Review this if several people share an email address.

When the group registration is paid, members with accounts are also added to the groups selected for the event in [Joomla Groups Settings](/features/users-access/joomla-groups-integration), or to the default groups of that plugin if it is enabled.

## Check The Setup

Submit a test group registration with new email addresses, then check **Users -> Manage**. If an account is missing, check `components/com_eventbooking/user_creation_error.txt`.
