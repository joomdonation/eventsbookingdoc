---
title: GDPR
media_order: 'gdpr_settings.png,gpdr_registration_form.png'
routes:
    default: "/features/privacy-registration-protection/gdpr"
    aliases:
        - "/basic-setup/gdpr"
taxonomy:
    category: [docs]
---

Events Booking provides privacy policy acceptance, an optional newsletter checkbox, and controls for recording IP addresses and removing account-linked data. Configure these to match how your site handles event registration information.

## Show the Privacy Policy

1. Create and publish the Joomla article containing your privacy policy.
2. Go to **Events Booking -> Configuration** and find **Privacy Policy (GDPR) Settings**.
3. Set **Show Privacy Policy Checkbox** to **Yes**.
4. Select **Privacy Policy Article**, or enter **Privacy URL** if the policy is on another page. A **Privacy URL** takes precedence over the selected article.
5. Save and open a registration form as a visitor.

![Privacy settings](gdpr_settings.png)

Registrants must select the privacy policy checkbox before submitting. The policy label links to your selected article or URL. If neither is configured, the checkbox is still shown, but there is no policy link to open.

To change the explanatory text, open **Events Booking -> Translation**, select the relevant frontend language, and search for `EB_AGREE_PRIVACY_POLICY_MESSAGE`. See [Translation](/features/language-wording/translation).

![Registration privacy and newsletter choices](gpdr_registration_form.png)

## Keep Newsletter Choice Separate

Set **Show Subscribe To Newsletters Checkbox** to **Yes** to offer an optional newsletter choice. The AcyMailing and Mailchimp integrations then check that choice before subscribing the registrant.

Privacy acceptance does not subscribe someone to a newsletter. You must also configure the event's lists or audiences and the integration plugin. See [Newsletter Integration](/integrations/newsletters-integration), including its group registration considerations.

## Review Stored and Emailed Information

- **Show GDPR Agreement On Email** includes the agreement information in supported registration email details. It defaults to **No**.
- **Store User IP** controls whether new registration records store the user's IP address. It defaults to **Yes**. Changing the setting does not remove IP addresses already stored.

The privacy checkbox and newsletter choice apply to the submitted booking. Check the group billing/member forms and shared cart checkout if you use those workflows; do not assume they record separate acceptance for every attendee.

## Account Deletion

The optional [User - Events Booking plugin](/features/users-access/user-events-booking) can remove data when a Joomla account is deleted. In **System -> Plugins**, review **Delete user's registrations** and **Delete user's events**. Both default to **No**; enabling the plugin alone does not activate deletion.

Choose these options deliberately. Deleting an account's registration can also remove its linked group member records. Review events owned by the account before enabling event deletion. This is account-linked deletion, not a general erasure process for guest bookings, emails, backups, or records held by payment/newsletter services.

## Check the Setup

Try submitting a test booking without accepting the policy, then accept it and complete the booking. Check that the policy opens for a guest and that newsletter subscription follows the separate choice. Inspect a new registration and its emails to verify your IP and agreement settings.

These controls support your site's privacy process; selecting them is not, by itself, a determination that the whole site meets GDPR requirements.
