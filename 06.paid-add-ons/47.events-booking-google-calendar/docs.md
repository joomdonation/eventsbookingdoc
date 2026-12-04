---
title: 'Events Booking - Google Calendar'
published: true
media_order: 'create_new_project.png,enable_google_calendar_api.png,create-service-account.png,add-people-and-group.png,share-with-people.png,calendar_id.png,events-booking-google-calendar-plugin-params.png,category-calendar-mapping.png'
---

To synchronize Events Booking events with Google Calendar, go to **System -> Plugins** and enable **Events Booking - Google Calendar**. Then follow the steps below.

### Create a Google Cloud Project
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Click **Select a project** -> **New Project**.
3. Enter a name (e.g., `EB - Google Calendar`) and click **Create**.

![create_new_project](create_new_project.png "create_new_project")

### Enable the Google Calendar API

1. Open the project, then click **Enable APIs and services**.
2. Search for **Google Calendar API**.
3. Click **Google Calendar API** -> **Enable**.

![enable_google_calendar_api](enable_google_calendar_api.png "enable_google_calendar_api")

### Create a Service Account

1. Go to **IAM & Admin -> Service Accounts**.
2. Click **+ CREATE SERVICE ACCOUNT** at the top.
3. Fill in the following:
   - **Service account name**: (e.g., `eb-google-calendar-bot`)
   - Click **Create and continue**.
4. In the **Grant this service account access to the project** step, skip assigning roles and click **Continue**, then **Done**.

![create-service-account](create-service-account.png "create-service-account")

### Create and Download a JSON Key File
1. Find your new service account in the list and click on its name.
2. Go to the **Keys** tab.
3. Click **Add Key** -> **Create new key**.
4. Choose **JSON** format, then click **Create**.
5. A `.json` key file will be downloaded to your computer. **Keep this file safe!**
6. Rename the downloaded file to **service-account.json** and upload it to the **plugins/eventbooking/googlecalendar/credentials** folder on your site.

### Share Your Google Calendar with the Service Account
1. Open [Google Calendar](https://calendar.google.com/).
2. Hover over the calendar you want to use, click its three-dot menu, and select **Settings and sharing**.
3. Scroll down to **Share with specific people or groups**.
4. Click **Add people** and enter your service account’s email (e.g., `joomla-calendar-bot@your-project.iam.gserviceaccount.com`).
5. Set permissions to **Make changes to events** and click **Send**.
6. On the same **Settings and sharing** page, find the **Calendar ID** and copy it. You will enter this value in the plugin's **Calendar ID** parameter below.

![add-people-and-group](add-people-and-group.png "add-people-and-group")
![share-with-people](share-with-people.png "share-with-people")
![calendar_id](calendar_id.png "calendar_id")


### Configure Events Booking - Google Calendar plugin

1. Go to **System -> Plugins** and open **Events Booking - Google Calendar**.
2. Enter the ID copied above in **Calendar ID**, enable the plugin, and save.
3. By default, events are synchronized to Google Calendar without a category restriction. To synchronize only events from particular categories, select them in **Categories**.
4. The calendar entered in **Calendar ID** is the default destination. To use a different calendar for a category, configure the mapping on the **Category - Calendar Mapping** tab.

![events-booking-google-calendar-plugin-params](events-booking-google-calendar-plugin-params.png "events-booking-google-calendar-plugin-params")
![category-calendar-mapping](category-calendar-mapping.png "category-calendar-mapping")

When you save a **published** event with both **Event Date** and **Event End Date** set, the plugin synchronizes it with the selected Google Calendar. It also synchronizes any child events.
