---
title: 'Fix Error Deleting Inaccessible File'
---

You may encounter an error such as:

> Joomla\Filesystem\File::delete: Failed deleting inaccessible file autoload.php

The earlier workaround on this page concerned a historical Joomla filesystem issue. The [original Joomla issue report](https://github.com/joomla/joomla-cms/issues/23504) discusses file permissions and `chmod` behavior; it is not a current Events Booking installation procedure.

For a current Joomla installation, keep the exact error and ask your hosting provider to check file ownership, write/delete permissions and any PHP restrictions for the affected path. Confirm that Joomla and Events Booking are compatible versions before retrying the update.

Do not apply the old edit that bypassed Joomla's filesystem check as a general fix. See [Update Does Not Work](/troubleshootings/update-does-not-work) for download problems and [Getting Help](/getting-started/getting-help) if the filesystem error remains.
