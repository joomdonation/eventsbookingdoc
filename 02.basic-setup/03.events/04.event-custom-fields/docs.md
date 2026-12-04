---
title: 'Event Custom Fields'
taxonomy:
    category:
        - docs
media_order: 'event-custom-fields.png,event-extra-information.png'
---

Event custom fields store extra information about an event, such as its speaker, duration, or equipment requirements. Administrators enter these values when editing the event, and Events Booking can display them with the event information or insert them into messages and documents.

These are different from [registration custom fields](/basic-setup/custom-fields), which collect information from registrants. For example, **Speaker** is an event field; **Dietary Requirements** is a registration field. Displaying adult and child prices in an event field does not configure ticket prices or change the registration amount.

## Enable Event Custom Fields

1. Go to **Events Booking -> Configuration** and set **Enable Event Custom Fields** to **Yes**.
2. Save Configuration, then reopen it and look for the **Event Custom Fields** tab.
3. If the tab is missing, enable **Editor - CodeMirror** in Joomla's plugin manager and reopen Configuration.

The field definitions use XML. If you are unfamiliar with XML, ask your site developer to define the fields; administrators can then enter the event values without editing XML again.

## Define the Fields

On **Event Custom Fields**, keep a copy of the existing XML before changing it. Add definitions inside the existing **fieldset**, keeping the surrounding structure and any fields you already use. Do not replace existing definitions with the example below.

For a speaker field, add this definition, or use the existing **field_speaker** definition if it is already present:

```xml
<field name="field_speaker" type="text" label="Speaker" size="50" description="" />
```

Give each field a unique **name** and a readable **label**. Keep the name unchanged after entering event values or using its tag in messages.

You can also edit **components/com_eventbooking/fields.xml** directly. Keep a backup of your definitions when maintaining the site.

![Event Custom Fields](event-custom-fields.png "Event Custom Fields")

## Choose a Field Type

The **type** attribute controls the input shown when editing an event. Use the [Joomla Standard Form Fields reference](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/) for the available types, supported attributes, and XML examples. These are Joomla form fields defined in XML, rather than fields created through Joomla's article custom field manager.

Start with simple types that suit the event information you need:

| Field type | XML type | Example use |
| --- | --- | --- |
| [Text](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/text/) | **text** | A speaker's name or a short duration description. |
| [Textarea](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/textarea/) | **textarea** | Longer equipment or arrival notes. |
| [Checkboxes](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/checkboxes/) | **checkboxes** | Several available facilities, such as Wi-Fi and parking. |
| [Radio](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/radio/) | **radio** | One choice, such as an event format of Online or In Person. |

For example, add a multiline equipment field inside the same **fieldset** as the speaker field:

```xml
<field name="field_equipment" type="textarea" label="Equipment"
       rows="4" cols="50" description="What should attendees bring?" />
```

For **checkboxes** and **radio**, define the available choices with child **option** elements as shown in the linked Joomla examples. Use readable option values when those values will be displayed as event information.

## Enter Values for an Event

1. Save the field definitions.
2. Open an event and select **Extra Information**.
3. Enter its values, such as **Alex Nguyen** for **Speaker**, then save the event.

**Display Event Custom Fields In Separate Tab**, under **Configuration -> Backend Submit Event Form**, controls whether these fields appear in **Extra Information** or within **Basic Information**. Check this setting if the fields are not where you expect them.

Attributes such as **required="true"** are not checked on save unless **Validate Event Custom Fields** in Configuration is set to **Only Frontend**, **Only Backend**, or **Both**. It is set to **No** by default.

![Extra Information](event-extra-information.png)

The event details and list layouts determine where event information appears. Check the layouts used by your site after adding fields.

## Control Frontend Display

The following optional XML attributes control display of an event field:

| Attribute | Purpose |
| --- | --- |
| **access="1"** | Limit display to the specified Joomla viewing access level. **1** is normally **Public**; use the actual viewing access level ID from your site for other audiences. This is an access level ID, not a user group ID. |
| **show="false"** or **show="0"** | Omit the field from the standard event field display while retaining its value for supported message and document tags. |
| **language="en-GB"** | Display the field for the specified frontend language only. Omit the attribute for a field used across languages. |

For example, add **show="false"** if a field should be used in a confirmation email without appearing in the standard event information table. Review any tags you have inserted into public descriptions separately. Display attributes do not make a value confidential wherever it is used.

## Use Event Custom Fields In Email, Invoice, Ticket, Certificate

Use the field name in uppercase inside square brackets. For a field named **field_speaker**, the tag is **[FIELD_SPEAKER]**.

For example, add **Your speaker is [FIELD_SPEAKER].** to an event confirmation email. Events Booking replaces the tag with the value entered for that event. Use the same naming convention in supported invoice, ticket, and certificate layouts.

## Check the Result

1. Enter different speaker names for two test events and confirm that each frontend event displays its own value.
2. Check both event lists and event details on the layouts you use.
3. If you use access or language attributes, test as the relevant visitor and language.
4. Complete a test registration and inspect the email or generated document containing **[FIELD_SPEAKER]**. Check that the value is inserted and the raw tag is absent.

If fields stop appearing after an XML change, check the XML structure and field names against your saved copy before entering more event data.
