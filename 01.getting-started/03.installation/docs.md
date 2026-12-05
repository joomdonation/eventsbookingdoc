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

After purchasing Events Booking, you receive the extension download by email. You can also download it from [My Downloads](https://joomdonation.com/my-downloads.html).

### Install the Component, Modules, and Plugins

1. Extract the outer download bundle, `event_booking_unzip_first.zip`. **Do not upload this bundle to Joomla's installer.**
2. Locate `com_eventbooking.zip` in the extracted files. **Do not extract this ZIP file.** This is the complete installation package; the outer bundle also contains a **Language Packages** folder.
3. Upload this `com_eventbooking.zip` through **System -> Install -> Extensions**. Joomla installs the component and its bundled modules and plugins together.

After installation, open **Components -> Events Booking**.

![Events Booking dashboard](dashboard.png)

You can now review the [essential configuration](/getting-started/configuration). Modules still need to be published and assigned to the required pages, and optional integration plugins may need to be enabled and configured before use.

### Optional: Community Builder Registration History

The CB Registration History plugin displays registration history within **Community Builder**. It is optional; Events Booking does not require Community Builder.

If your site uses Community Builder and you want this integration, install [plug_cb_ebregistrationhistory.zip](plug_cb_ebregistrationhistory.zip) through **Components -> Community Builder -> Plugins management**, using Community Builder's plugin installer.

## Update Events Booking

You can update through Joomla after configuring a Download ID, or install the downloaded package manually. Back up your site before updating.

<a id="check-for-new-version"></a>
<a id="check-for-updates"></a>
<a id="update"></a>

### Update Through Joomla

Configure your **Download ID** once to install Events Booking updates directly from the Joomla administrator area.

1. Get your **Download ID** from [Download IDs](https://joomdonation.com/download-ids.html) on our website.
2. Enter it in **Events Booking -> Configuration -> Download ID** and save.

Generate a unique Download ID for each website. You can use that site's Download ID for all our extensions installed on it. Access to downloads depends on your account's download entitlement.

When a new version is available, the Events Booking dashboard displays an update notice. Click **Update Now!** to open Joomla's extension updates page, select Events Booking, and install the update. You do not need to download the package manually. After updating, check for errors and test event display and registration on your site.

![Update notification example](update_notification.png)

The screenshot is an example; the version number and appearance may differ from your installation.

### Update Manually

Download Events Booking from [My Downloads](https://joomdonation.com/my-downloads.html), extract the bundle, and install `com_eventbooking.zip` over the existing installation. **Do not uninstall Events Booking before updating it.**

Updates from Events Booking versions earlier than **3.7.0** require an intermediate update to **3.17.6** first. Contact support for that package and the appropriate update sequence, especially if the site still runs Joomla 3.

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

After transferring the database and files, install the current compatible Events Booking package on the destination. This updates its database schema and extension files. If that version is already installed, reinstall the package so bundled files copied from the old site are updated too.

If you need help completing the move, [submit a support ticket](https://joomdonation.com/support-tickets.html) in the **Events Booking** category.

<a id="upgrade-to-joomla-4joomla-5"></a>

## Upgrading from Joomla 3

**Events Booking 4.9.7** is the Joomla 3-compatible version available at the time of writing. It is maintained without new features; request the package from support if needed. The current release requires **Joomla 4.2.0 or later** and cannot be installed while the site still runs Joomla 3.

Before migrating, back up the site and test the migration on a copy. Contact support to confirm the Events Booking package and update sequence for your starting versions. Follow Joomla's migration guidance for the Joomla upgrade itself.

If you build a replacement site instead of upgrading the existing site, use [Move Data from One Site to a New Site](#move-data-from-one-site-to-a-new-site) above and review the user and file migration requirements carefully.
