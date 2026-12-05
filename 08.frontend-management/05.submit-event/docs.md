---
title: 'Submit Event'
media_order: 'fontend-submit-event-form-fields-settings.png,frontend-submit-event-simple-layout.png,frontend-submit-event-default-layout.png,frontend-submit-event-permissions.png'
taxonomy:
    category: [docs]
---

Users with the required permissions can submit events from the frontend. Follow these steps to allow frontend submissions.

## Permission Configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select the user group, such as **Registered**, and set **Front-end event submission** to **Allowed**. Joomla permissions are inherited, so child groups such as **Author**, **Editor**, and **Publisher** also receive this permission.

![frontend-submit-event-permissions](frontend-submit-event-permissions.png "frontend-submit-event-permissions")

To let users change their events after submitting them, also allow **Edit Own**.

Users can only choose published categories which their access levels allow. Check the **Submit Event Access Level** setting of your categories.

## Create Menu Item
Create an Events Booking menu item of type **Submit Event** or **Submit Event - Simple Layout**. Users open it, fill in the form, and save the event. The menu item has these settings:

| Setting | Purpose |
| --- | --- |
| **Default Category** | Category selected on a new event. |
| **Categories** | Limit the categories which users can choose from this menu item. Leave it empty to list all categories they can submit to. |
| **Intro Text** | Text displayed at the top of the form. |

You should also create a [Manage Events](/frontend-management/manage-events) menu item so that logged in users can manage the events they submitted.

## Choose submission form layout
The **Default** layout includes most of the settings available in the administrator area and is useful for users who manage your organization’s events. The **Simple** layout offers fewer settings and is useful when your users submit their own events.

The **Submit Event - Simple Layout** menu item always uses the simple layout. To use the simple layout everywhere, including the **Submit Event** menu item, go to **Events Booking -> Configuration**, open the **General** tab, and set **Frontend Event Submission Form Layout** to **Simple**.

**Submit Event Default Layout**

![frontend-submit-event-default-layout](frontend-submit-event-default-layout.png "frontend-submit-event-default-layout")

**Submit Event Simple Layout**

![frontend-submit-event-simple-layout](frontend-submit-event-simple-layout.png "frontend-submit-event-simple-layout")

## Show/Hide fields on submit event form
The fields on the submit event form are configurable. Go to **Events Booking -> Configuration**, open the **Submit Event Form Fields** tab, and choose which fields to show.

![fontend-submit-event-form-fields-settings](fontend-submit-event-form-fields-settings.png "fontend-submit-event-form-fields-settings")

## Control status of events submitted from frontend of your site
The status of a new event depends on the **Show Published** setting on the **Submit Event Form Fields** tab, and on the **Edit State** permission:

| **Show Published** | User has **Edit State** | Status of a new event |
| --- | --- | --- |
| **Yes** (default) | Yes | The user chooses it on the form. |
| **Yes** (default) | No | Unpublished. |
| **No** | Yes or No | The value of **Default Event Status** in Configuration, which is unpublished by default. |

To review events before they appear on your site, keep **Show Published** set to **Yes** and do not give submitters the **Edit State** permission. An administrator then reviews and publishes each new event.

## Locations Settings
To let users choose from all published locations when submitting an event, go to **Events Booking -> Configuration**, open the **General** tab, and set **Show All Locations In Frontend Event Submission Form** to **Yes**. Set it to **No** to let them choose only their own locations.

You should also consider allowing users to submit locations so that they can create locations while submitting events. Users with that permission see an **Add New Location** button on the form. See [permission configuration for locations](/frontend-management/manage-locations#permission-configuration).

## After Submission
Logged in users who click **Save & Close** are normally returned to the page they came from or to the Manage Events page. Guests, if you allow them to submit events, are redirected to the **Submit Event Redirect URL** set on the **General** tab, or to your home page if it is empty.

If guests can submit events, consider enabling [captcha](/features/privacy-registration-protection/captcha) to prevent spam. Guests cannot manage their events afterwards.

## Notification Emails
Go to **Events Booking -> Emails & Messages** and open **Submit Event Email Messages** to change these emails.

| Email | When it is sent | Details |
| --- | --- | --- |
| New event submission | A new event is submitted from the frontend. Logged in submitters receive a confirmation. Administrators are notified at the category's **Notification Emails** addresses, or the ones in Configuration if the category has none. | [New Event Submission Email](/email-tags/new-event-submission-email) |
| Event approved | An unpublished event is published. It is sent to the user who created the event, unless that user has the **Configure ACL & Options** permission. | [Event Approved Email](/email-tags/event-approved-email) |
| Event update | A user edits an existing non-recurring event from the frontend. It is sent to the **Notification Emails** addresses in Configuration. | [Event Update Email](/email-tags/event-update-email) |

Commonly used tags in the new event submission emails are:

- **[NAME]** (name of the user who submits the event)
- **[USERNAME]** (username of that user)
- **[EMAIL]** (email address of that user)
- **[EVENT_TITLE]**
- **[EVENT_DATE]**
- **[EVENT_ID]**
- **[CATEGORY]** (main category of the event)
- **[EVENT_LINK]** (link to edit the event: on the frontend in the user email, and in the administrator area in the administrator email)
