---
title: 'Registration Form'
media_order: 'individual_registration_form.png,group_registration_number_members.png,group_registration_members_information.png,group_registration_billing_information.png'
---

Registration forms collect the booking person's and, where enabled, attendees' information, then let the booking person complete registration and any required payment. For the individual/group workflow, you can link directly to either form for one event.

Choose the site-wide workflow before creating these links. Individual/group registration uses **Activate Shopping Cart = No**. With the cart enabled, visitors add events and quantities to the cart before using its checkout. See [Events: Basic Concept](/basic-setup/events/basic-concept) for the workflow choices and optional cart attendee forms.

## Individual Registration Form
Use this form to register one person. Visitors can open it using **Register (Individual)** on an event list or details page, or from a menu item. The event must allow individual registration.

To create a direct link, choose **Events Booking -> Individual Registration Form** as the menu item type and select **Event** on **Details**. Publish the menu item with the intended access and language, then open it as a visitor.

![Individual Registration Form](individual_registration_form.png)

## Group Registration Form
The group form books several places for the same event. Visitors can open it using **Register (Group)** on an event list or details page, or from a menu item. The event must allow group registration; its minimum and maximum group sizes control the quantities offered.

For a direct link, create an **Events Booking -> Group Registration Form** menu item and select **Event** on **Details**.

The usual flow is shown below. Depending on the event's settings, a fixed group size can skip the quantity step, attendee information can be omitted, and the billing step can be hidden for a free event.

### 1. Number Members

Enter the number of people to register.

![Number Members](group_registration_number_members.png)

### 2. Members Information

Enter each attendee's details when **Collect Members Information In Group Registration** is enabled. This global setting can be overridden for the event. If it is disabled, the booking collects the organizer's details and place count without a separate form for every attendee.

![Members Information](group_registration_members_information.png)

### 3. Billing Information

Enter the booking person's information, select any applicable payment method, and complete registration. **Show Billing Step For Free Events** controls whether free group bookings also collect billing information.

![Billing Information](group_registration_billing_information.png)

## Customize Registration Form

Under **Events Booking -> Custom Fields**, publish the fields you need, set their required status and titles, and add extra questions. Use **Display In** to distinguish the billing form from attendee forms; changing a field's title does not change who answers it. For example, collect a purchase-order number once from the booking person and dietary requirements from each attendee.

See [Custom Fields](/basic-setup/custom-fields), the [Display In matrix](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers), and [Custom Fee Fields](/basic-setup/custom-fields/custom-fee-fields) for assignments, conditional questions, and extras that change the price.

If visitors should be able to create a Joomla account during registration, enable **User Registration Integration** under **Events Booking -> Configuration**. This is separate from collecting attendee information or restricting registration to existing accounts.

## Check the Full Booking

Test the links as a visitor, including any required login, registration dates, capacity, and field validation. A direct form link does not bypass the event's registration rules.

For group bookings, enter different answers for two attendees and confirm that the saved booking contains the intended billing and member records. For paid bookings, check the total and the final payment status as well as the completion message. See [Quick Setup](/getting-started/quick-setup#5-complete-a-test-registration) for a complete first test.
