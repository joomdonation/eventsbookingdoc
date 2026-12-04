---
title: Plugins
taxonomy:
    category:
        - docs
---

### Extend Events Booking With Plugins

Plugins add optional features to Events Booking: extra information on events, rules for registration, automated actions, notifications, and integrations. Enable only the ones you need.

## Using Plugins

1. Go to **System -> Plugins** and search for the plugin name. Most are named **Events Booking - ...**; content, search, and other Joomla plugin types start with their type, such as **Content - ...**.
2. Open the plugin, set its parameters, set **Status** to **Enabled**, and save.
3. If the plugin adds settings to events, edit an event and open the plugin's tab.
4. Test the result with a sample event or registration before relying on it.

Keep these points in mind:

- **Plugin settings and event settings.** Plugin parameters apply to the whole site. A tab on the event form applies to that event only. Some features do nothing until you configure the event, and some let event values override the plugin defaults.
- **Frontend event submission.** Several plugins have a **Show On Frontend** setting which also adds their tab to the frontend event form.
- **Timing.** Automated actions run at different moments, such as on submission, on payment, on cancellation, or on check-in. Check the guide, especially if you use offline payments, group registration, or waiting lists.

## Choose By Goal

### Add Content To Events

- [Speakers](/plugins/speakers), [Agendas](/plugins/agendas), [Sponsors](/plugins/sponsors-plugin), and [Gallery](/plugins/gallery): add these sections to an event.
- [Attachments](/plugins/attachments): attach several files to an event.
- [Related Events](/plugins/related-events): link to other events.
- [Map](/plugins/map-plugin): show a map on the event details page.
- [Registrant List](/plugins/registrants-list) and [Waiting List](/plugins/waiting-list): show who registered or is waiting.
- [Jcomments](/plugins/jcomments): allow comments on events.

### Set Up Tickets And Event Options

- [Ticket Types](/plugins/ticket-types): sell different tickets with their own prices and limits.
- [Additional Dates](/plugins/additional-dates): add specific dates to an event.
- [Fields Assignment](/plugins/fields-assignment): assign custom fields from the event form.
- [Auto Event Data](/plugins/auto-event-data): calculate registration, publication, cancellation, and discount deadlines relative to each event's start.
- [Zoom Integration](/plugins/zoom-integration): add paid registrants to a Zoom meeting or webinar.

### Control Who Can Register

- [Prevent Overlap Registration](/plugins/prevent-overlap-registration): block registrations for events at overlapping times.
- [Event Dependencies](/plugins/event-dependencies): require registration for another event first.
- [Emails Restriction](/plugins/emails-restriction): block email addresses or patterns.

### Automate Users, Registrations, And Memberships

- [Joomla Groups Integration](/plugins/joomla-groups-integration): assign Joomla user groups on registration.
- [Assign Checked-in Registrants To User Groups](/plugins/assign-checked-in-registrants-to-user-groups): assign groups at check-in.
- [Group Member Account](/plugins/group-member-account): create accounts for group members.
- [Auto Group Members](/plugins/auto-group-members): generate group members without entering each person's details.
- [Auto Registration](/plugins/auto-registration): register people for additional events.
- [Move Registrants](/plugins/move-registrants): move people from the waiting list after a cancellation.
- [Coupon Generator](/plugins/coupon-generator): create coupons for paid registrants.
- [Auto Membership](/plugins/auto-membership): subscribe registrants to Membership Pro plans.
- [User - Events Booking](/plugins/user-events-booking): keep registration data in step with user profiles.
- [Additional Event Managers](/plugins/additional-event-managers): let more users manage an event's registrants.

### Send Notifications And Track Activity

- [New Events Notification](/plugins/new-events-notification): announce newly created events.
- [Full Event Notification](/plugins/full-event-notification): learn when an event is full.
- [Registration Threshold Notification](/plugins/registration-threshold-notification): notify your team when booked places reach selected milestones.
- [Delete Event Notification](/plugins/delete-event-notification): notify administrators when events are selected for deletion.
- [Failure Payment Notification](/plugins/failure-payment-notification): learn about failed payments.
- [Checked In Notification](/plugins/checked-in-notification): email registrants after a ticket scan.
- [Webhook](/plugins/webhook): send registration data to another system.
- [Google Analytics Purchase](/plugins/google-analytics-purchase) and [Meta Pixel Purchase](/plugins/meta-pixel-purchase): send conversion events.
- [Actions Log](/plugins/actions-log): record actions in Joomla's User Actions Log.

### Show Events Elsewhere And Help Visitors Find Them

- [Content - Category](/plugins/content-category), [Content - Event](/plugins/content-event), [Content - Registration Form](/plugins/content-registration-form), and [Content Speakers](/plugins/content-speakers): embed Events Booking content in articles.
- [Content Restriction](/plugins/content-restriction): show text only to registrants.
- [Smart Search](/plugins/smart-search): include events in Joomla Smart Search.
- [Google Structured Data](/plugins/google-structured-data): describe events to search engines.

### Generate PDF Files

- [MPDF](/plugins/mpdf): use the mPDF library for invoices, tickets, certificates, and other PDFs.

## Reminders And Maintenance Tasks

Reminders, handling of unpaid registrations, registrant list emails, and cleanup jobs now run as [Scheduled Tasks](/scheduled-tasks). These older system plugins were removed in version 5.0.7:

| Removed plugin | Current replacement |
| --- | --- |
| [Offline Payment Handle](/plugins/offline-payment-handle) | [Offline Payment Handle task](/scheduled-tasks/offline-payment-handle) |
| Incomplete Payment Notification | [Incomplete Payment Registrations Notification task](/scheduled-tasks/incomplete-payment-registrations-notification) |
| System - Email Registrants | [Email Registrants List task](/scheduled-tasks/email-registrants-list) |
| System - Clean Emails Log | [Clean Emails Log task](/scheduled-tasks/clean-emails-log) |
