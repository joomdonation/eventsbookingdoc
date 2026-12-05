---
title: 'Zoom Integration'
media_order: 'Events Booking Zoom Plugin Instructions.pdf,zoom-settings.png'
routes:
    default: "/integrations/zoom-integration"
    aliases:
        - "/plugins/zoom-integration"
taxonomy:
    category: [docs]
---

Use **Events Booking - Zoom App** to add people who register for an event to a Zoom meeting or webinar automatically, and to include their join link in emails.

## Requirements

- A Zoom account which can create Server-to-Server OAuth apps.
- A meeting or webinar with **registration enabled**. Webinars require a Zoom plan which includes webinars.

## Create The Zoom App

1. Follow Zoom's guide to [create a Server-to-Server OAuth app](https://developers.zoom.us/docs/internal-apps/create/) in the Zoom App Marketplace.
2. Event subscriptions are not needed, because Events Booking does not receive webhooks from Zoom.
3. On the **Scopes** page, add the **Meeting** and **Webinar** permissions, including those which allow adding registrants. The choices available depend on your Zoom role; ask your Zoom administrator if they are missing.
4. Complete the required information and **activate** the app.
5. Note the **Account ID**, **Client ID**, and **Client Secret**. Keep the secret private.

## Configure The Plugin

1. Go to **System -> Plugins**, open **Events Booking - Zoom App**, and enter **Account ID**, **Client ID**, and **Client Secret**.
2. Enable the plugin and save.
3. Add or edit an event and open the **Zoom Settings** tab.
4. Enter the **Meeting ID** to add registrants to a meeting, or the **Webinar ID** to add them to a webinar. Spaces in the ID are ignored.

![zoom-settings](zoom-settings.png "zoom-settings")

The plugin setting **Show On Frontend** (default **No**) adds the tab to the frontend event submission form.

## When Registrants Are Added

The registrant is sent to Zoom when the registration becomes **Paid**: after a successful online payment, when a free registration is completed with paid status, or when a pending (for example, offline payment) registration is later marked as paid. Pending and waiting list registrations are not sent.

Zoom receives the contact details of the person on the registration, including name and email. Group members are not registered individually by a normal group booking. In shopping cart checkout, the person is added to the meeting or webinar of each event in the cart which has an ID.

Cancelling a registration in Events Booking does not remove the person from Zoom.

## Send Meeting Or Webinar Information

Use these tags in registration emails:

| Tag | Content |
| --- | --- |
| `[ZOOM_START_TIME]` | Start time of the meeting or webinar |
| `[ZOOM_JOIN_URL]` | The registrant's join URL |
| `[ZOOM_TOPIC]` | Topic of the meeting or webinar |

The tags stay empty until the person has been added to Zoom, so do not rely on them in messages sent while payment is pending.

## Troubleshooting

If the tags are empty:

1. Confirm that the registration is paid and the event has the correct ID.
2. Confirm that registration is enabled on the meeting or webinar. See Zoom's instructions for [webinar registration](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0061631) and [meeting registration](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0065026).
3. Confirm that the Zoom app is activated and has the required scopes.
4. Check the error details recorded in the file `plugins/eventbooking/zoomapp/zoomapp_response.txt`.
