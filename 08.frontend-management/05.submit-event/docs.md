---
title: 'Submit Event'
media_order: 'fontend-submit-event-form-fields-settings.png,frontend-submit-event-simple-layout.png,frontend-submit-event-default-layout.png,frontend-submit-event-permissions.png'
taxonomy:
    category:
        - docs
---

Users with the required permissions can submit and manage their own events from the frontend. Follow these steps to allow frontend submissions.

## Permission Configuration

Go to **Events Booking -> Configuration** or any Events Booking page in the administrator area. Click **Options** in the toolbar, select the user group, such as **Registered**, and set **Front-end event submission** to **Allowed**. Check its effective permission and test with an account in that group. To let users edit their submitted events later, also review **Edit Own**; publication changes require **Edit State**.

![frontend-submit-event-permissions](frontend-submit-event-permissions.png "frontend-submit-event-permissions")

## Create Menu Item
Create an Events Booking menu item of type **Submit Event** or **Submit Event - Simple Layout**. Users open it to complete the event form. Also create a [Manage Events](/frontend-management/manage-events) menu item if users should return to their submitted events.

On the submission menu item, **Categories** restricts which categories are offered, while **Default Category** chooses the initial selection. The user's category submission access still applies.

## Choose submission form layout
The **Default layout** includes most of the settings available in the administrator area and is useful for users who manage your organization’s events. The **Simple layout** offers fewer settings and is useful when visitors submit their own events.

To use Simple Layout, go to **Events Booking** -> **Configuration**, open the **General** tab, and set **Frontend Event Submission Form Layout** to **Simple Layout**.

**Submit Event Default Layout**

![frontend-submit-event-default-layout](frontend-submit-event-default-layout.png "frontend-submit-event-default-layout")

**Submit Event Simple Layout**
![frontend-submit-event-simple-layout](frontend-submit-event-simple-layout.png "frontend-submit-event-simple-layout")

## Show/Hide fields on submit event form
The fields on submit event form are configurable. You can go to Events Booking -> Configuration, look at **Submit Event Form Fields** tab, choose to show/hide the fields you want.

![fontend-submit-event-form-fields-settings](fontend-submit-event-form-fields-settings.png "fontend-submit-event-form-fields-settings")

## Control status of events submitted from frontend of your site
When the **Published** field is shown, users with **Edit State** set to **Allowed** can choose Published or Unpublished. Without that permission, new submissions are saved as Unpublished for review. If you hide the **Published** field under **Submit Event Form Fields**, new events instead use **Default Event Status**.

For moderated submissions, leave **Default Event Status** at Unpublished as well as withholding **Edit State** from submitters. Test the actual form with an account in the intended group. Editing an existing event without publication permission keeps its current status. An administrator or another authorized user must publish an unpublished event before it appears on the site.

## Locations Settings
To let users choose from all locations when submitting an event, go to Events Booking -> Configuration, open the General tab, and set **Show All Locations In Frontend Event Submission Form** to **Yes**. Set it to **No** to let them choose only their own locations.

To let users create venues too, configure [frontend location management](/frontend-management/manage-locations#permission-configuration) and offer a [Submit Location](/frontend-management/submit-location) menu item.

## Notification Emails
Configure submission notifications under **Events Booking -> Emails & Messages**. Search for the submission messages, or use **Submit Event Email Messages** in the legacy grouped view:

**User Email Subject**
**User Email Body**
**Admin Email Subject**
**Admin Email Body**

You can use the following tags for these messages:
- **[NAME]** (Name of user who submit event)
- **[USERNAME]** (Username of user who submit event)
- **[EVENT_TITLE]**
- **[EVENT_DATE]**
- **[EVENT_ID]**
- **[EVENT_LINK]** (Frontend event-edit link in the submitting user's email; administrator event-edit link in the administrator notification.)

See [New Event Submission Email](/email-tags/new-event-submission-email) for the message settings, recipients and tag context. Submit a test event as the intended user, confirm its saved status, then check both emails and the links they contain.
