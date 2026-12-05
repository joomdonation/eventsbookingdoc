---
title: 'Custom Fee Fields'

media_order: 'radio-custom-field-display.png,radio-fee-fields.png,text-custom-fee-field.png'
taxonomy:
    category: [docs]
---

Use custom fee fields for paid extras, donations, or charges calculated from answers on the registration form. For example, let attendees choose a meal package or buy printed course materials.

Set **Fee Field** to **Yes** to include a field in fee calculation. Use **Radio**, **List**, or **Checkboxes** for priced options, and **Text**, **Number**, or **Range** for numeric input. You can have several fee fields on the same form.

The field fees are added to the event registration amount. Discounts, tax, and payment charges can also affect the final amount, so check the complete payment breakdown rather than treating this as the final total in every setup.

<a id="radio-list-single-dropdown-custom-field-type"></a>

## One Priced Choice: Radio or Single-select List

Suppose registrants choose a package. The existing screenshots use these membership choices:

| Values | Fee Values |
| --- | --- |
| Basic Member (Free) | 0 |
| Silver Member (+10$) | 10 |
| Gold Member (+20$) | 20 |

1. Set **Field Type** to **Radio**, or choose **List** with **Multiple** set to **No**.
2. Enter the three labels in **Values**, one per line.
3. Enter **0**, **10**, and **20** in **Fee Values**, one per line in the same order.
4. Set **Fee Field** to **Yes**. Leave **Fee Formula** empty for this simple option-to-fee mapping.
5. To preselect Silver, enter its exact label, **Silver Member (+10$)**, in **Default Values**.

![Radio Custom Fee Field](radio-fee-fields.png)

![Radio custom fee field display](radio-custom-field-display.png)

Selecting Basic adds nothing, Silver adds 10, and Gold adds 20 in the event's currency. The amount written in an option's label is explanatory text; **Fee Values** determines the charge. Keep labels and fees aligned when adding or reordering options.

For an event extra, use the same setup with **No Meal**, **Lunch**, and **Lunch and Dinner** instead of membership choices.

## Several Extras: Checkboxes or Multiple-select List

Use **Checkboxes**, or **List** with **Multiple** set to **Yes**, for independent extras. Set **Values**, **Fee Values**, and **Fee Field** as above. Events Booking adds the fee of each selected option.

For example, **Printed Workbook** with a fee of 10 and **Evening Reception** with a fee of 20 add 30 when both are selected. With the screenshot's membership example, selecting both Silver and Gold also adds 30; use a single-choice field if those options should be mutually exclusive.

## Entered Amount: Donation

To collect a donation in addition to the event price:

1. Set **Name** to **donation_amount** and **Title** to **Donation Amount**.
2. Choose **Text** for **Field Type**.
3. Set **Fee Field** to **Yes**.
4. Enter **[FIELD_VALUE]** in **Fee Formula**. (For **Text**, **Number**, and **Range** fee fields, an empty formula also charges the entered number.)
5. Set **Data Type Validation** to **Number**. Add **numeric|min:0** to **Server Validation Rules** so negative or nonnumeric submitted values are rejected.

Entering 10 adds 10; entering 20 adds 20. The editor removes **eb_** from newly entered field names, so the older screenshot's name may differ from the name you save now.

![Text Custom Fee Field](text-custom-fee-field.png "text-custom-fee-field")

## Calculate a Charge from Quantity

For printed workbooks costing 15 each, create a **Number** field named **workbook_quantity**:

- **Min:** 0
- **Step:** 1
- **Default Values:** 0
- **Fee Field:** Yes
- **Fee Formula:** `[FIELD_VALUE] * 15`
- **Server Validation Rules:** `integer|min:0`

Entering 2 adds 30. Add a **Max** and a corresponding server `max` rule if there is a maximum number per booking. This limits the entered number for that booking; [Quantity Field](/basic-setup/custom-fields/custom-field-quantity) instead limits saved selections of predefined options across registrations.

## Fee Formula Reference

Use arithmetic operators `+`, `-`, `*`, and `/`, with parentheses where needed.

| Placeholder | Value used |
| --- | --- |
| [FIELD_VALUE] | The current field's entered value, converted to a number. Use it for numeric input. It does not look up the fee attached to an option label. |
| [NAME_OF_CUSTOM_FIELD_IN_UPPERCASE] | The referenced field's numeric input, or the fee associated with its selected option(s). Use the field's actual saved **Name** in uppercase. |

For example, if a numeric field's saved name is **eb_quantity**, its tag is **[EB_QUANTITY]**. If its saved name is **workbook_quantity**, use **[WORKBOOK_QUANTITY]**. A reference to an option field uses the selected option's **Fee Values**, or their sum for multiple selections. It does not use the displayed label or the result of that field's own fee formula.

For a Radio field named **meal_package**, use **[MEAL_PACKAGE] * 2** to double the selected option's mapped fee. Do not use **[FIELD_VALUE] * 2** when the option values are descriptive text.

A field referenced by a formula must be available on the same form. If a separate quantity field is only an input to another field's formula, leave its **Fee Field** set to **No** to avoid charging for it twice. Fields hidden by a dependency do not contribute their fee.

## Discounts and Registration Forms

**Discountable** controls whether the field's fee contributes to discount calculations. Set it to **No** for an extra that should not receive coupon or member discounts.

Choose [Display In](/basic-setup/custom-fields/add-new-custom-field#display-in-choose-who-answers) carefully, because it determines how many times an extra can be charged:

| Where the fee field is answered | How the fee is added |
| --- | --- |
| Individual registration form | Once for the registration. |
| Group billing form | Once for the group. |
| Group member forms | For each member, according to that member's answer. |
| Shopping cart billing form | Once for the whole checkout, however many events or attendees are in the cart. It is recorded with the first event in the cart, so that event's tax rate applies to it. |
| Shopping cart attendee forms | For each attendee of each event, according to that attendee's answer. These forms require **Collect Members Information In Shopping Cart**. |

For a per-person extra such as a meal, use **Both Group Member Form And Individual Registration Form** and make sure member information is collected. For a one-time extra such as a donation, use a billing-related option. A fee field set to **All** can appear on both the billing form and the attendee forms, and each selection is charged.

To charge a group billing extra per person without asking each member, use **[NUMBER_REGISTRANTS]** in the calculation, for example a **Fee Values** entry of **[NUMBER_REGISTRANTS] * 10**. On the shopping cart billing form, use **[CART_NUMBER_REGISTRANTS]** for the total number of places in the cart, or **[CART_NUMBER_EVENTS]** for the number of events.

Test the full fee calculation with the group sizes or cart combinations your site offers.

## Check the Calculation

1. Test every single-choice option, several multiple-choice combinations, and an empty optional field.
2. For entered amounts, test zero, a normal amount, a decimal where allowed, and invalid or negative input.
3. For conditional extras, select the extra, then change the controlling answer so it is hidden. Confirm its fee is removed.
4. Repeat with multiple group members or a cart containing several events and attendees, as applicable.
5. Complete a test registration and compare the displayed total with the saved amount and confirmation details.

See [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side) for numeric rules and [Custom Field Quantity](/basic-setup/custom-fields/custom-field-quantity) for limited option availability.
