---
title: 'Quick Setup'
media_order: 'add_new_category.png,add_new_event.png,configure_payment_plugin.png,add_menu_item.png,upcoming_events.png,individual_registration_form.png,group_registration.png,menu-item-type.png,event-registration-buttons.png'
published: true
taxonomy:
    category: [docs]
---

Use this walkthrough to create one event, display it on your site, and complete a test registration. It assumes Events Booking is installed and you have reviewed the [essential configuration](/getting-started/configuration).

Before creating the event, confirm your **Currency**, **Notification Emails**, and **Send Notification Emails** settings. For a paid event, decide whether your entered prices include tax.

The example uses the individual and group registration workflow, with **Activate Shopping Cart** set to **No**. Start with a free event if you want to check registration without setting up an online payment provider. If your first event is paid, complete the payment step below as well.

## 1. Create a Category

Create a published **Workshops** category at **Events Booking -> Setup -> Categories**, with **Access Level** set to **Public**. You can use an existing category instead. Leave the other settings at their defaults; see [Categories](/basic-setup/categories) for subcategories and shared settings.

[View an example category form](add_new_category.png).

## 2. Create an Event

Go to **Events Booking -> Events -> Events** and create an event. Use the following starting values, adjusting the title and date for your test.

| Setting | Example or guidance |
| --- | --- |
| **Title** | Introduction to Joomla Workshop |
| **Category** | Workshops, the category you just created. |
| **Event Date** | A future date and time. |
| **Event End Date** | Enter the end date and time if needed. |
| **Price** | **0** for a free event, or the amount per person for a paid event. |
| **Event Capacity** | **20** places for this example. A value of **0** means unlimited capacity. |
| **Registration Type** | **Only Individual Registration** for the first test, or **Both Individual and Group Registration** if you also need group bookings. |
| **Access** and **Registration Access** | **Public**, so visitors can view and register for the event. |
| **Published** | Publish the event so it is available on the frontend. |
| **Short Description** | A brief summary for event lists. |
| **Description** | Details visitors should read before registering. |

Add an image and location if needed. Leave **Registration Start Date** blank so registration can open immediately, and leave **Cut Off Date** blank or set it to a future date. Set **Free Events Registration Status** to **Paid** for the free test event. Use **Pending** when you need to approve free registrations manually.

See [Add New Event](/basic-setup/events/add-new-event) for the full field reference, or [view an example event form](add_new_event.png).

Before testing, review [Custom Fields](/basic-setup/custom-fields) to make sure the registration form collects the information you need. If you allow group bookings, decide whether to collect details for each member or only the person making the booking, using **Collect Members Information In Group Registration**.

To charge for optional extras, add [custom fee fields](/basic-setup/custom-fields/custom-fee-fields). A zero event price can still result in a payment when paid options are selected.

## 3. Configure Payments for a Paid Event

Skip this step only if the registration total is zero, including any custom fee fields.

Go to **Events Booking -> Setup -> Payment Plugins**. Configure and publish the payment methods you want to offer, and unpublish those you do not want registrants to use.

- For **online payments**, follow the instructions for your chosen [payment plugin](/basic-setup/payment-plugins). Check its credentials, currency, test or live mode, and any required payment notification or webhook settings.
- For **offline payments**, configure **Offline Payment** (`os_offline`) and provide instructions explaining how registrants should pay. Review its **Registration Status** setting: use **Pending** if you need to confirm receipt of payment before marking the registration **Paid**.

[View an example payment plugin configuration](configure_payment_plugin.png).

For an online payment test, use the provider's test mode and test credentials where supported. Switch to live credentials and any corresponding live notification settings before accepting real payments.

## 4. Display the Event on Your Site

Create an accessible, published menu item with **Menu Item Type** set to **Events Booking -> Upcoming Events - Timeline Layout**.

For this first test, leave category and other event filters unrestricted so the new event is included. You can narrow the list later or choose another [frontend layout](/frontend-items).

![Upcoming Events menu type and category selection](menu-item-type.png)

[View the full menu item screenshot](add_menu_item.png).

Open the menu item on the frontend. You should see your event in the list and be able to open its details.

![Individual and group registration buttons on an event listing](event-registration-buttons.png)

[View the full event listing screenshot](upcoming_events.png).

If it does not appear, check that the event is not marked **Hidden**, that the event and its category are published, their access levels allow the visitor to see them, the event date is in the future, and the menu item's filters include the event.

## 5. Complete a Test Registration

Test from the frontend as the kind of visitor who will use your site. If registration is public, use a private browser window or log out of your administrator account first.

1. Open the event and choose individual registration.
2. Complete the form using an email address you can check.
3. If you configured optional extras, select them and check that the calculated amount, currency, and tax are correct. Submit the registration. For a paid event, complete the online payment test or follow the offline payment flow you configured.
4. Check the completion message and the registrant's email inbox.
5. Open **Events Booking -> Registrants** in the administrator area and find the record. Check the attendee information, event, amount, and status. If an expected Pending online registration is not listed, review **Themes -> Registrants Management -> Show Incomplete Payment Records** in Configuration.
6. Check that the administrator notification reaches the configured recipient.

A free registration normally receives **Paid** status even though no money changes hands. You can change this using **Free Events Registration Status** for the event. An offline registration follows the payment plugin's configured status; completing its form does not confirm that money has been received. For online payments, check that a successful payment changes the registration to **Paid**.

If you allow group registration, repeat the test with several people and check both the billing information and any group member details you collect.

Example forms: [individual registration](individual_registration_form.png) and [group registration](group_registration.png).

## Before Accepting Real Registrations

Confirm that the event details, price, registration fields, terms or privacy checkboxes, and [email messages](/emails-messages/configuration) are correct. If you enabled PDF invoices or tickets, check their contents and delivery too.

For a paid event, verify the payment process from start to finish, including the final registration status. A return to the website alone is not enough to confirm that payment notifications are working.

If registration succeeds but emails do not arrive, see [Notification Email Doesn't Work](/troubleshootings/notification-email-doesnt-work). If you cannot resolve a problem, see [Getting Help](/getting-started/getting-help).
