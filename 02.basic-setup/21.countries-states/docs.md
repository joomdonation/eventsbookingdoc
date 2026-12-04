---
title: 'Countries & States'
taxonomy:
    category:
        - docs
media_order: 'countries-managemens.png,states-management.png'
---

Events Booking maintains country and state lists for registration addresses. The country field lets registrants select a country, and the state field loads entries belonging to that country. These are registrant address fields; they are separate from an event location's address.

## Manage Countries

1. Go to **Events Booking -> Setup -> Countries**.
2. Click a country name to edit it, or click **New** to add one.
3. Enter **Country Name**, **Country Code 2**, and **Country Code 3**. Use the correct two-letter and three-letter country codes, such as **US** and **USA** for the United States.
4. Set **Published** to **Yes** to offer the country on the registration form, then click **Save & Close**.

![Countries management](countries-managemens.png)

Unpublish countries you do not want visitors to select rather than deleting records you may need again. Publishing controls the country dropdown; it does not change existing registrations.

## Manage States

1. Go to **Events Booking -> Setup -> States** and use the country filter to find the relevant entries.
2. Click a state name to edit it, or click **New**.
3. Select **Country Name**, enter **State Name**, and complete **State Code 2** and **State Code 3** as appropriate for the entry.
4. Set **Published** and save.

![States management](states-management.png)

Assign each state to the correct country. For example, a state assigned to Canada will not appear when the registrant chooses the United States.

## Configure the Registration Fields

Under **Events Booking -> Setup -> Custom Fields**, review the existing core **Country** and **State** fields. Keep their internal names (`country` and `state`) unchanged. Configure their titles, **Published**, **Required**, assignment, and **Display In** settings to match your forms. See [Custom Fields](/basic-setup/custom-fields).

Use **Default Country** in Configuration for the site's default country. Test a fresh guest form: a logged-in user's profile, earlier registration, or current session can supply another saved country.

Country names are used as registration values and to find the corresponding state entries. Renaming a country or state after accepting bookings does not rewrite addresses already saved. Check related [Tax](/basic-setup/tax-rules) rules, defaults, and profile integrations before changing existing names or codes.

## Check the Result

Open a fresh frontend registration form and change the country. Confirm that the state list changes to the entries assigned to it. Test billing and member forms when offering group registration, and the shared billing form for cart checkout.

If a country is missing, check its publication status and the registration field's configuration. If states are missing, verify the selected country, the state-to-country assignment, and the state field setup. A country with no state entries cannot supply a populated state dropdown; review whether the field should be required for your audience.
