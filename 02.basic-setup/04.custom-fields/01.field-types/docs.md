---
title: 'Supported Field Types'
taxonomy:
    category:
        - docs
---

Choose a field type according to the answer you need. Use **Text** for a short answer, **Textarea** for a longer answer, and a selection field for predefined choices. **Heading** and **Message** organize or explain the form without collecting an answer.

The names below match the **Field Type** dropdown.

| Field Type | Purpose and common setup |
| --- | --- |
| Text | A single-line answer, such as a job title. Can also collect a numeric amount for a fee formula. |
| Url | A website address. |
| Email | An email address. Use the existing core Email field for the main registration email. |
| Number | A numeric input. Configure **Min**, **Max**, and **Step**. |
| Tel | A telephone input. |
| Textarea | A multiline answer, such as accessibility requirements. |
| List | A dropdown. Enter one option per line in **Values**. Set **Multiple** to **Yes** to allow several selections. |
| Checkboxes | Several visible options; registrants can select more than one. |
| Radio | Several visible options; registrants select one. |
| Date | A date picker, such as for a date of birth. |
| Time | A time input. |
| Datetime | A date and time input. |
| Heading | Displays the field's **Title** as a section heading. |
| Message | Displays the field's **Description** as a message. |
| File | Lets registrants upload a file. Allowed extensions are controlled by **Attachment File Types** in Configuration. |
| Countries | A dropdown of published countries. |
| State | A dropdown of states for the selected country. |
| SQL | A dropdown populated by a database query; see below. |
| Range | A slider for a numeric value. Configure **Min**, **Max**, and **Step**. |
| Hidden | Holds a value without displaying a visible input. |
| Password | Masks characters while typing. This does not create a Joomla user password. |
| Editor | A rich text editor for formatted answers. |

Field types provide the input control. Use [validation rules](/basic-setup/custom-fields/validate-field-data-server-side) when submitted answers must meet additional requirements.

## Selection Fields

Use **Radio** or a single-select **List** for one answer, such as a workshop session. Use **Checkboxes** or a multiple-select **List** for independent choices, such as optional activities.

Enter each option on its own line in **Values**. To preselect an option, copy its exact text into **Default Values**. For multiple selections, enter each default on a separate line. Before changing option text on an existing field, review its effect on saved answers, dependencies, fees, and quantity counts.

Selection fields can control [conditional questions](/basic-setup/custom-fields/add-new-custom-field#dependency-settings-conditional-custom-fields), add [fees](/basic-setup/custom-fields/custom-fee-fields), or have [quantity limits](/basic-setup/custom-fields/custom-field-quantity).

## Country and State Fields

Use one country field and one state field on a form. The state list updates when the registrant changes the country. If there is a state field without a country field, Events Booking uses **Default Country** from Configuration.

## SQL Field (Advanced)

Use this field when a developer needs to populate choices from the database. Enter a SELECT query in **Default Values**. It must return columns named **value** and **text**: the stored answer and the label shown to registrants.

For example:

```sql
SELECT name AS value, name AS text FROM #__eb_countries WHERE published = 1 ORDER BY name
```

For a normal country selector, use **Countries** instead. Check that the expected options load on the frontend and the selected answer is saved.
