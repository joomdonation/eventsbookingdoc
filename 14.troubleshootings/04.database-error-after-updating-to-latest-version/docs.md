---
title: 'Database error after updating to latest version'
---

An SQL error after an update can indicate that the database schema was not fully updated. Back up the database before running a repair.

1. Log in to your site's administrator area.
2. Open **Events Booking -> Tools -> Fix Database Schema**.
3. Let the repair finish, then repeat the action that produced the error.

If the error prevents you from opening Events Booking, use this administrator URL while logged in:

```text
https://domain.com/administrator/index.php?option=com_eventbooking&task=update.update
```

Replace the domain and administrator path, including any Joomla subfolder. See [Tools](/tools#fix-database-schema) for the repair's purpose.

If the error remains, keep the exact SQL error and the versions you updated from/to and contact support. Repeated schema repair is not a substitute for investigating an unrelated database error.
