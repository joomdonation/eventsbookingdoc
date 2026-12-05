---
title: 'Newsletter Integration'

routes:
    default: "/integrations/newsletters-integration"
    aliases:
        - "/basic-setup/newsletters-integration"
taxonomy:
    category: [docs]
---

Newsletter integrations add event registrants to mailing lists in AcyMailing or audiences in Mailchimp. Use them to send ongoing newsletters through your chosen service. Registration confirmations and event reminders are handled separately by Events Booking.

## AcyMailing Integration

Install and configure AcyMailing on the same Joomla site and create the lists you want to use.

1. Go to **System -> Plugins** and enable **Events Booking - AcyMailing**.
2. Edit an event and open **Acymailing Settings**.
3. In **Newsletter Lists**, select the lists for that event and save.
4. Optionally enter comma-separated list IDs in the plugin's **Default Lists** for a shared fallback. An event's selection takes precedence; an empty event selection falls back to those defaults.

Use **Add Group Members To Newsletter?** if individual group members should also be subscribed. It defaults to **No**. Review **Remove From Lists When Registration Cancelled** if you want cancellation to remove the subscriber from the event's lists; it also defaults to **No**.

## Mailchimp Integration

Create the audiences, groups, and tags you need in your Mailchimp account before selecting them in Events Booking.

1. Follow Mailchimp's current [API key instructions](https://mailchimp.com/help/about-api-keys/). In the **Your API Keys** section, use **Create A Key**, give it a descriptive name, generate it, and copy the full key when it is shown. Mailchimp displays a newly generated key only once.
2. In **System -> Plugins**, open **Events Booking - Mailchimp**, enter the key in **API Key**, and enable the plugin. Keep the key private.
3. Edit an event and open **Mailchimp Settings**.
4. In **Assign to Audiences**, choose the audiences the registrants should join. Choose **Add to Groups** and **Add Tags** where those controls are available for your account.
5. Save the event and complete a test registration.

![Mailchimp integration settings](mailchimp-integration.png)

Cancelling a registration does not remove the contact from Mailchimp, so manage unsubscribing there if your process requires it.

The plugin's **Default Lists** accepts comma-separated audience IDs as a fallback when an event has no audience selection. With shopping cart checkout, the Mailchimp integration combines assignments from the events in that checkout.

Set **Double opt-in** to **Yes** if Mailchimp should require an email confirmation before subscribing the contact. It defaults to **No**. **Add Group Members To Newsletter?** also defaults to **No**; enable it only when your process should include individual members and their email addresses are collected.

## Let Registrants Choose Whether to Subscribe

Go to **Events Booking -> Configuration**, find **Privacy Policy (GDPR) Settings**, and set **Show Subscribe To Newsletters Checkbox** to **Yes**.

When this option is enabled, the newsletter integrations check whether the registrant selected the subscription checkbox. When it is disabled, the configured assignments are applied without that optional checkbox. The checkbox does not itself select a list or audience; configure those in the event/plugin settings above.

Use this built-in checkbox for newsletter choice. A separate Yes/No custom field alone does not control the current integrations. For privacy policy acceptance, see [GDPR](/features/privacy-registration-protection/gdpr); accepting a privacy policy and choosing a newsletter subscription are separate actions.

For group bookings, review the group member subscription setting as well as the billing person's choice. Do not assume every attendee has made a separate choice just because the organizer selected the checkbox. Cart checkout collects a shared billing choice rather than a choice on individual attendee forms.

## When Subscription Happens

The integrations process online registrations through the payment-success/approval workflow. Offline registrations can be added when saved, before the administrator marks payment as received. Do not use newsletter membership as proof of payment.

For AcyMailing, field synchronization can be configured through the registration field's **Newsletter Field Mapping** where supported. This differs from **Fields Mapping** used for profile population; see [Synchronize Profile Data](/features/users-access/synchronize-profile-data).

## Check the Result

Use a new test address, register with the checkbox selected, and inspect the selected lists/audiences, groups, and tags. Repeat without selecting the checkbox. For double opt-in, check the confirmation email and the contact's status in Mailchimp.

If no assignment occurs, check that the plugin is enabled, AcyMailing is installed or the Mailchimp key is valid, the event/default assignments are populated, the registration reached the appropriate workflow stage, and newsletter choice was recorded. Test group and cart bookings separately when offered.

When a Mailchimp request fails, the plugin can record the error in `plugins/eventbooking/mailchimp/mailchimp_api_errors.txt`. This file may contain registrant details; restrict web access to it and delete it after troubleshooting.
