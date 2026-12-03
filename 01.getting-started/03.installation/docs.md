---
title: 'Installation & Upgrade'
taxonomy:
    category:
        - docs
media_order: 'dashboard.png,update_notification.png,uninstall.png,plug_cb_ebregistrationhistory.zip'
---

## Before You Start

Check the [Requirements](/getting-started/requirements) and use an administrator account with permission to install extensions. Before updating an existing site, back up its files and database.

These instructions are for the current Events Booking release on Joomla 4.2 or later. For an existing Joomla 3 site, see [Upgrading from Joomla 3](#upgrading-from-joomla-3).

## Installation

The Events Booking download bundle is named **event_booking_unzip_first.zip**. Extract it first, then locate **com_eventbooking.zip**, the installation package. The bundle also contains a **Language Packages** folder.

### Install the Component, Modules, and Plugins

The **com_eventbooking.zip** package installs the component and its bundled modules and plugins together.

1. Go to **System -> Install -> Extensions**.
2. Upload **com_eventbooking.zip** using Joomla's extension installer. Do not upload the outer **event_booking_unzip_first.zip** bundle.
3. Wait for the installation to complete and check for any error messages.
4. Open **Components -> Events Booking**.

![Events Booking dashboard](dashboard.png)

You can now review the [essential configuration](/getting-started/configuration). Modules still need to be published and assigned to the required pages, and optional integration plugins may need to be enabled and configured before use.

### Optional: Community Builder Registration History

The CB Registration History plugin displays registration history within **Community Builder**. It is optional; Events Booking does not require Community Builder.

If your site uses Community Builder and you want this integration, install [plug_cb_ebregistrationhistory.zip](plug_cb_ebregistrationhistory.zip) through **Components -> Community Builder -> Plugins management**, using Community Builder's plugin installer.

<a id="check-for-new-version"></a>

## Check for Updates

Use Joomla's extension update page at **System -> Update -> Extensions** to check for available Events Booking updates. The Events Booking dashboard can also display an update notification.

![Update notification example](update_notification.png)

The screenshot is an example; the version number and appearance may differ from your installation.

<a id="update"></a>

### Update Through Joomla

1. Get your **Download ID** from [Download IDs](https://joomdonation.com/download-ids.html) on our website.
2. Enter it in **Events Booking -> Configuration -> Download ID** and save.
3. Check for updates under **System -> Update -> Extensions**, select Events Booking when an update is available, and install it.
4. Check for errors, then test event display and registration on your site.

Generate a unique Download ID for each website. You can use that site's Download ID for all our products installed on it. Access to downloads depends on your account's download entitlement.

Use the **extension updater**, rather than the Joomla core update component, to update Events Booking.

### Update Manually

Download Events Booking from [My Downloads](https://joomdonation.com/my-downloads.html), extract the bundle, and install **com_eventbooking.zip** over the existing installation using the same installer as for a new installation. **Do not uninstall Events Booking before updating it.**

For a very old installation, contact support before updating. An intermediate Events Booking version may be needed.

## Uninstall

To remove Events Booking, go to **System -> Manage -> Extensions**, select **Events Booking Package**, and choose **Actions -> Uninstall**. This removes the component and its bundled modules and plugins.

![Uninstall Events Booking Package](uninstall.png)

Events Booking retains its database tables when uninstalled, so its stored data can be available after reinstallation. Uninstalling the extension therefore does not completely erase its data.

If you also want to remove the stored database data, back up the database first. In a database management tool such as phpMyAdmin, identify the Events Booking tables by your site's table prefix followed by **eb_**; for example, **abc_eb_events**. Delete only the Events Booking tables you intend to remove. This permanently deletes the data in those tables.

## Move Data from One Site to a New Site

To move an Events Booking installation, transfer both its **database tables** and its **files**. The database contains events, registrations, and settings; images, attachments, and generated documents are stored separately.

Back up both sites before starting. If the destination already contains Events Booking data or files, decide how to preserve them before importing or copying anything.

### Transfer the Database Tables

1. Export the Events Booking tables from the old site's database. Their names start with the Joomla table prefix followed by **eb_**; for example, **abc_eb_events**.
2. If the destination uses a different Joomla table prefix, adjust the exported table names and references to use the destination prefix.
3. Import the tables into the destination database.

### Transfer Images, Attachments, and Documents

Copy the following folders, including their subfolders and files, from the old site to the same locations on the new site. The paths are relative to each site's Joomla root folder.

| Folder | What to transfer |
| --- | --- |
| **images/com_eventbooking** | Event images, thumbnails, and other images stored in this folder. |
| **media/com_eventbooking** | Event attachments, generated PDF invoices, tickets, certificates, QR codes, and other Events Booking files stored in this folder. Copy the entire folder, including its subfolders. |

Also copy any files stored outside these folders that your events or configuration use. For example, you may have chosen images from another folder, configured a custom attachments path, or used a custom logo in an invoice or certificate layout. Keep their relative paths the same, or update the corresponding settings and links on the new site.

Copy any existing generated documents you want to retain. A database export does not include these files.

### Complete and Check the Move

1. After transferring the database and files, install the current compatible Events Booking package on the destination. This updates its database schema and extension files. If that version is already installed, reinstall the package so bundled files copied from the old site are updated too.
2. Review configuration, payment credentials, and payment notification or webhook URLs for the new site.
3. Create or review the Joomla menu items and module assignments used to display Events Booking. These are not transferred with the Events Booking database tables alone.
4. Check event lists and details, including images. Test attachment downloads and access to existing invoices, tickets, and certificates where applicable.
5. Complete a test registration and check payment status, email delivery, and any PDF attachments before accepting real registrations.

Registration records can reference Joomla users and other site data. If the destination was built separately, those references may not match its user IDs or other records. Contact support if you are unsure how to preserve these relationships.

<a id="upgrade-to-joomla-4joomla-5"></a>

## Upgrading from Joomla 3

**Events Booking 4.9.7** is the Joomla 3-compatible version available at the time of writing. It is maintained without new features; request the package from support if needed. The current release requires **Joomla 4.2.0 or later** and cannot be installed while the site still runs Joomla 3.

Before migrating, back up the site and test the migration on a copy. Contact support to confirm the Events Booking package and update sequence for your starting versions. Follow Joomla's migration guidance for the Joomla upgrade itself.

If you build a replacement site instead of upgrading the existing site, use [Move Data from One Site to a New Site](#move-data-from-one-site-to-a-new-site) above and review the user and file migration requirements carefully.
