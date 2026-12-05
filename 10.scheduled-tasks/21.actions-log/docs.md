---
title: 'Actions Log'
media_order: user_actions_log_eventsbooking.png
routes:
    default: "/scheduled-tasks/actions-log"
    aliases:
        - "/plugins/actions-log"
taxonomy:
    category: [docs]
---

**Action Log - Events Booking** records who performs important actions in Events Booking, using Joomla's User Actions Log:

- Add or edit an event.
- Publish, unpublish, or delete events.
- Add or edit a registrant from a registrant management form.
- Publish, unpublish, or delete registrants.
- Export registrants from the administrator area.

## Set Up

1. Go to **System -> Plugins** and enable **Action Log - Events Booking**. Joomla's user actions log system plugin must also be enabled.
2. Perform a test action, such as editing an event.
3. Go to **Users -> User Actions Log** to view the record.

![user_actions_log_eventsbooking](user_actions_log_eventsbooking.png "user_actions_log_eventsbooking")

Only actions performed after the plugin is enabled are recorded. A visitor submitting the public registration form is not logged by this plugin, and it is not a complete history of every changed value.
