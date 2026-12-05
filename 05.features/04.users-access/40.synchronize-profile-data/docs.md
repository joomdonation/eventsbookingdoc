---
title: 'Synchronize Profile Data'

routes:
    default: "/features/users-access/synchronize-profile-data"
    aliases:
        - "/basic-setup/synchronize-profile-data"
taxonomy:
    category: [docs]
---

Profile integrations use information already associated with a Joomla user to populate the event registration form. Some integrations can also save mapped registration answers back to the user's profile.

For example, a returning customer can have their address and phone filled in automatically. This is different from subscribing someone to a [newsletter](/integrations/newsletters-integration), assigning Joomla user groups, or creating a paid Membership Pro subscription.

## Choose the Profile Integration

Enable the integration for the profile system actually used by your site. Third-party integrations require the corresponding extension to be installed and configured.

<a id="membership-pro"></a>

| Profile system | Plugin in System -> Plugins | Direction |
| --- | --- | --- |
| Joomla profile and user custom fields | Events Booking - Userprofile | Populate the form; optionally save mapped profile/custom field values back. |
| Membership Pro | Events Booking - Membership Pro | Populate the form from existing profile data. |
| Community Builder | Events Booking - CB | Populate the form; optionally save mapped values back. |
| JomSocial | Events Booking - Joomsocial | Populate the form and save mapped values back. |
| EasySocial | Events Booking - Easysocial | Populate the form from existing profile data. |
| Easy Profile | Events Booking - Easy Profile | Populate the form; optionally save mapped values back. |
| Contact Enhanced | Events Booking - Contact Enhanced | Populate the form from existing profile data. |

For Joomla's standard profile fields, also enable and configure **User - Profile**. The Events Booking plugin also supports mapping Joomla user custom fields.

## Map Registration Fields

1. Go to **System -> Plugins** and enable the chosen Events Booking profile plugin.
2. Go to **Events Booking -> Setup -> Custom Fields** and open a registration field.
3. In **Fields Mapping**, select the matching field supplied by the integration and save.
4. Repeat for each field you want to populate. For example, map the registration phone field to the profile's phone field.
5. Log in as a test user whose profile already contains values, then open the event registration form.

Keep field types and option values compatible. A text address can map naturally to a text field, but a selection list needs values that the receiving field understands. See [registration Custom Fields](/basic-setup/custom-fields) for field setup.

## Decide Whether to Save Answers Back

These plugin settings default to **Yes**:

- **Events Booking - Userprofile:** **Save Registration Data To User Profile**.
- **Events Booking - CB:** **Save Registration Data To CB Profile**.
- **Events Booking - Easy Profile:** **Save Registration Data To Easy Profile**.

Set the relevant option to **No** if you only want to fill the form from the profile. When enabled, saving registration data can change mapped values on an existing profile, not only a newly created profile. Test with an account whose profile can safely be changed.

### Update Existing Registrations When a Profile Changes

The [User - Events Booking plugin](/features/users-access/user-events-booking) can also copy later profile edits into registrations already linked to the account. Enable it together with **Events Booking - Userprofile**, then set **Synchronize Data** to **Yes**, or to **Only To Registrations Of Upcoming Events**. It defaults to **No**. This concerns Joomla user custom field data, so test with one account and check which registration values change before enabling it on a live site.

Membership Pro, EasySocial, and Contact Enhanced integrations read existing profile information; they do not create or update those extensions' profile records from registration answers.

## Accounts and Registration Types

Profile lookup needs an identified user account. An anonymous guest's email address alone is not a profile login. Joomla account creation is controlled by Events Booking's user registration settings; enabling a profile plugin alone does not require or create an account for every guest.

Group billing details belong to the account making the booking. Separate attendee answers do not automatically identify a different Joomla account for every attendee. Shopping cart checkout uses shared billing fields. Test those workflows separately before relying on profile updates.

## Check the Setup

Use an existing test account to check populated values. Change a mapped answer, complete the booking, and inspect the profile to confirm whether saving back matches your plugin setting. For an integration that only reads data, check that the third-party profile remains unchanged.

If fields are empty, check that the user is logged in, the target profile contains data, the integration is enabled, and **Fields Mapping** is configured. Existing registration/session data can also populate the form, so use a fresh test session when checking profile lookup.
