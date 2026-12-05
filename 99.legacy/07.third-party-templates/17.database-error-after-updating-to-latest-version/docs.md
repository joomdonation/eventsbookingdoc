---
title: 'Database error after updating to latest version'
routes:
    default: "/third-party-templates/database-error-after-updating-to-latest-version"
visible: false
searchable: false
taxonomy: {}
---

An SQL error after an update can indicate that the database is missing fields added by the new version. Follow these steps to update the schema.

1. Log in to the administrator area of your site
2. Open Events Booking, then Tools -> Fix Database Schema.

The tool updates the database schema to the latest version. You can also run it by opening the following URL after logging in to your site’s administrator area.

https://domain.com/administrator/index.php?option=com_eventbooking&task=update.update

(Of course https://domain.com/administrator must be replaced with URL to access to administrator area of your site)


