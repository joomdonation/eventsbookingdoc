---
title: 'Add New Custom Field'
taxonomy:
    category:
        - docs
---

Create a registration custom field when the existing core fields do not collect the information you need. For example, add **Dietary Requirements** for each attendee or **Purchase Order Number** for the person paying.

## Create a Basic Field

1. Go to **Components -> Events Booking -> Custom Fields** and click **New**.
2. Assign the field to the required events or categories. The available controls depend on [Field Assignment Options](/basic-setup/custom-fields/field-assignment-options).
3. Enter a unique **Name**, such as **dietary_requirements**, and a clear **Title**, such as **Dietary Requirements**.
4. Choose **Field Type**. For this example, choose **Textarea**.
5. Choose **Display In** according to who should answer. For an attendee question, select **Both Group Member Form And Individual Registration Form**.
6. Set **Required**, **Access**, and **Published** as needed. Use **Public** access and **Yes** for publication when all visitors should see it.
7. Click **Save & Close**, then open the frontend registration form to check it.

Start with these settings and leave advanced options at their defaults until needed.

## Display In: Choose Who Answers

Group registration can collect information in two places: the **group member form** collects details for each attendee, while the **group billing form** collects details from the person making the booking. Billing details are not automatically a separate answer for each attendee.

Shopping cart checkout has one shared billing form. When **Collect Members Information In Shopping Cart** is set to **Yes** in Configuration, it also displays attendee forms for each event: booking three places for one event produces three attendee forms for that event. These use the same **Display In** choices as group member forms.

The table shows which forms can include a field, provided its assignment, publication, access, and dependency settings also allow it. Attendee columns apply only when the corresponding member collection setting is enabled.

| Display In option | Individual form | Group billing form | Group member form | Cart billing form | Cart attendee form |
| --- | --- | --- | --- | --- | --- |
| All | Yes | Yes | Yes | Yes | Yes |
| Individual Registration Form | Yes | No | No | Yes | No |
| Group Registration Billing Form | No | Yes | No | Yes | No |
| Both Individual And Group Registration Billing Form | Yes | Yes | No | Yes | No |
| Group Member Form | No | No | Yes | No | Yes |
| Both Group Member Form And Individual Registration Form | Yes | No | Yes | No | Yes |

New custom fields default to **Both Group Member Form And Individual Registration Form**. Review this setting when creating a billing field; this default includes cart attendee forms when enabled, but not the shared cart billing form.

Common choices:

- **Dietary Requirements:** use **Both Group Member Form And Individual Registration Form** to collect an answer from each attendee.
- **Purchase Order Number:** use **Both Individual And Group Registration Billing Form** to collect it from the person making the booking.
- **A question for every form:** use **All**. In group registration, it can then appear in both the member and billing forms.
- **Cart billing:** use **Both Individual And Group Registration Billing Form** for a question answered once by the booking person. The table shows the other choices accepted by this shared form.
- **Cart attendees:** enable **Collect Members Information In Shopping Cart**, then use **Group Member Form** or **Both Group Member Form And Individual Registration Form** for attendee questions. Choose **All** only when the question should also appear on the billing form.

Group member fields only appear when your group registration setup collects member information. See [Events: Basic Concept](/basic-setup/events/basic-concept) for the registration workflows.

## Basic Settings

| Setting | Description |
| --- | --- |
| Category / Field Assignment / Events | Choose which events use the field. See [Custom Fields Assignment](/basic-setup/custom-fields/custom-fields-assignment) for exact combinations. |
| Name | The internal identifier. Use letters, numbers, and underscores, without spaces. The editor removes **eb_** from a newly entered name, so use a name such as **dietary_requirements** directly. Keep existing names unchanged once used in registrations, formulas, or integrations. Core field names are read-only. |
| Title | The label registrants see. |
| Display In | Choose the forms using the table above. |
| Show On Registration Type | When waiting lists are enabled, choose **All**, **Standard Registration**, or **Waiting List**. |
| Access | Choose who can see the field. Use **Public** for a normal visitor field. |
| Required | Set to **Yes** to require an answer when the field is displayed. |
| Read-only | For supported text inputs, display the value without letting the registrant edit it. Use this when the value is supplied by a default or integration. |
| Published | Set to **Yes** to make the field available on applicable forms. |
| Description | Add guidance about the expected answer. Its presentation depends on the form layout. For a **Message** field, this is the message itself. |

## Field Settings

Only the controls relevant to the selected type or feature are shown.

| Setting | Description |
| --- | --- |
| Field Type | Choose how the answer is entered. See [Supported Field Types](/basic-setup/custom-fields/field-types). |
| Values | For **List**, **Radio**, and **Checkboxes**, enter one option per line. |
| Default Values | Enter the initial value. For selection fields, use the exact option text; enter multiple defaults on separate lines. For **SQL**, this setting contains the query instead. Defaults can be replaced by prefilled or previously entered data. |
| Prompt Text | For **List** and **SQL**, enter a prompt to guide selection. |
| Multiple | For **List** and **SQL**, choose whether several options can be selected. |
| Min / Max / Step | For **Number** and **Range**, set the numeric limits and increment. |
| Fee Field / Fee Values / Fee Formula / Discountable | Configure [Custom Fee Fields](/basic-setup/custom-fields/custom-fee-fields) when an answer changes the price. |
| Quantity Field / Quantity Values | Configure [Custom Field Quantity](/basic-setup/custom-fields/custom-field-quantity) when options have limited availability. |
| Input Mask | Guide text entry into a format. See [Input Mask](/basic-setup/custom-fields/input-mask). |

## Group Member Options

These settings modify a field already assigned to the group member form, including optional cart attendee forms. They do not add it to that form or affect the billing form. In a cart, the first-member rules apply separately to the first attendee for each event.

| Setting | Effect |
| --- | --- |
| Only Show For First Group Member | Show it for member 1 and hide it for later members. |
| Only Require For First Group Member | With **Required** set to **Yes**, require it for member 1 and make it optional for later members. |
| Hide For First Group Member | Hide it for member 1 and show it for later members. |
| Not Required For First Group Member | With **Required** set to **Yes**, make it optional for member 1 and required for later members. |

Choose settings that agree with each other. Test a booking with at least two members rather than checking only the first member.

## Dependency Settings (Conditional Custom Fields)

Use a conditional field when a follow-up question is relevant only to certain answers. For example, show **Dietary Details** only when someone selects **Other** in **Meal Preference**.

1. Create and publish **Meal Preference** as a **Radio** field. Enter **Standard**, **Vegetarian**, and **Other** on separate lines in **Values**, then save it.
2. Create **Dietary Details** as a **Textarea** field.
3. Set **Depend On Field** to **Meal Preference**. The dropdown lists published **List**, **Checkboxes**, and **Radio** fields.
4. In **Depend On Options**, select **Other**. The dependent field appears when a selected answer matches one of these options.
5. Give both fields compatible event assignments, **Display In**, and access settings. Put the controlling field before its dependent field in the form order.
6. Set **Required** to **Yes** if details are necessary when the follow-up field appears, then save and test both matching and nonmatching answers.

For a **Checkboxes** controller, selecting any configured matching option can show the dependent field. Clearing those options hides it again. Hidden dependent fee fields are excluded from fee calculation.

The existing screenshots illustrate another example: choosing **PHP**, **HTML**, or **CSS** in **Programming Languages** shows the corresponding version question.

![Dependency Setup](dependency_fields.png)

![How conditional custom fields work](conditional_custom_fields.png)

The editor also provides **Depend On Ticket Types** and **Payment Method** for specialized forms. Use these only when the question applies to the selected ticket types or payment method, and test the actual registration workflow.

## Display and Output Settings

| Setting | Description |
| --- | --- |
| Css Class | Add CSS classes to the input for custom styling. |
| Place Holder | Add a short hint inside a supported input. Keep a meaningful **Title** as well. |
| Size / Input Size | Adjust input sizing where supported by the field and layout. |
| Container Size | Choose the field container's width for arranging fields in columns. |
| Max Length | Limit the number of characters in supported text inputs. |
| Rows / Cols | Adjust the dimensions of multiline inputs. |
| Extra | Additional HTML attributes for advanced customization. Prefer the dedicated **Read-only** setting when applicable. |
| Position | Place the field above payment information, below payment information, or below payment methods. Check the result in your form layout. |
| Show On Registrants Management | Include the field in the backend registrants list. |
| Show On Public Registrants List | Include the field on the public registrants list. Enable this only for answers you intend to publish. |
| Show On Registration History | Include the field in registration history. |
| Hide On Email / Hide On Export | Omit the field from the corresponding standard output. |
| Populate From Previous Registration | Allow the field to be prefilled from a previous registration. |

On an existing field, **Receive Confirmation Email** can be available for billing-related **Display In** choices. Use it for an additional email address that should receive the registrant's confirmation. Integration plugins can add mapping controls or tabs. Multilingual sites can also show a **Translation** tab for translated labels, descriptions, options, defaults, and placeholders.

## Validation

Use **Data Type Validation** to generate browser **Validation Rules**, and **Server Validation Rules** to check submitted answers. **Validation Error Message** provides a custom error message. **Data Filter** changes or filters the supplied value; it does not replace validation.

See [Client-side Validation](/basic-setup/custom-fields/validate-field-data-client-side) and [Server-side Validation](/basic-setup/custom-fields/validate-field-data-server-side) for syntax and examples.

## Check the Result

Test the field as a visitor, including valid, empty, and invalid answers. For conditional fields, switch the controlling choice several times and check required-field messages and fees. Complete a registration and confirm that the answer is stored against the intended billing or group member record. For a cart with attendee collection enabled, book at least two places for each of two events and check both the shared billing answers and each event's attendee answers.
