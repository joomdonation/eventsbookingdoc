---
title: 'Registration Form'
media_order: 'individual_registration_form.png,group_registration_number_members.png,group_registration_members_information.png,group_registration_billing_information.png'
taxonomy:
    category: [docs]
---

The **Registration Form** page lets visitors enter their details and pay if required to register for an event. There are two types of registration form.

## Individual Registration Form
Use this form to register one person. Visitors can open it using the registration button on the events list or event details page, or from a menu item.

To give visitors a direct link to this page, create an **Events Booking** menu item of type **Individual Registration Form** and choose the **Event** you want users to register for.

![Individual Registration Form](individual_registration_form.png)

If **Reduce Registration Process** is enabled, a logged-in user who clicks the individual registration button for a free event without ticket types or fee fields is registered immediately, without filling in the form.

## Group Registration Form
The **group registration form** lets visitors register several people together. Visitors can open it using the group registration button on the events list or event details page, or from a menu item.

To give visitors a direct link to this page, create an **Events Booking** menu item of type **Group Registration Form** and choose the **Event** you want users to register for.

Group registration typically involves the following three steps.

1. **Number of members.** Enter the number of people to register.
![Number Members](group_registration_number_members.png)

2. **Members information.** Enter the details of each group member.
![Members Information](group_registration_members_information.png)

3. **Billing information.** Enter the billing information, choose a payment method, and complete the registration.
![Billing Information](group_registration_billing_information.png)

Some steps can be skipped:

- The first step is skipped when the event's minimum and maximum group sizes are the same.
- The members information step is skipped when **Collect Member Information** is set to **No** for the event, or globally.
- The billing step can be skipped for free events when member information is collected. Set **Show Billing Step For Free Events** to **Yes** if you always want it.

If the event doesn't set a minimum group size, **Default Min Number Of Registrants For Group Registration** is used, or 2 if that is empty too.

## When the Form Cannot Be Opened

The event's **Registration Type** must allow the kind of registration you link to. Before displaying the form, Events Booking also checks that the visitor can register:

- Guests who don't have the required access level are asked to log in.
- Visitors enter the event password first, if the event has one.
- If registration hasn't started, has closed, or the event is full without a waiting list, the visitor sees a message and returns to the event page.
- If the event is full and its [waiting list](/features/registration-options/waiting-list) is enabled, the visitor can join the waiting list.

If your site uses the shopping cart, the registration buttons add events to the cart, and visitors complete them together at checkout.

## Customize Registration Form
The registration form in Events Booking is fully customizable.

1. **User registration integration**: To let registrants create an account on your site while registering, go to **Events Booking -> Configuration** and set **User Registration Integration** to **Yes**.
2. **Show or require fields**: Go to the [Custom Fields](/basic-setup/custom-fields) management page to publish or unpublish a field, or mark it as required.
3. **Change field titles**: Edit a custom field to change its title, for example from **Organization** to **Company**.
4. **Add fields**: Events Booking creates a set of core fields, such as **First Name** and **Last Name**, when you install it. Add your own custom fields to collect more information. With fee fields, the registration price can depend on what the registrant selects.
5. **Different fields per event**: Use [custom fields assignment](/basic-setup/custom-fields/custom-fields-assignment) to show fields only for certain events or categories.

Submit a test registration after changing the form, and check the price, emails, and registration record.
