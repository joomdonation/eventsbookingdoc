---
title: 'Validate Field Data - Server Side'
taxonomy:
    category: [docs]
---

Server-side validation checks answers in PHP when the registration form is submitted. Use it for requirements such as a minimum donation, a maximum number of extra items, or the length of a membership number. It complements [client-side validation](/basic-setup/custom-fields/validate-field-data-client-side), which provides immediate browser feedback.

## Configure Server Validation

1. Go to **Events Booking -> Setup -> Custom Fields** and edit the field.
2. Set **Required** to **Yes** if an answer is mandatory. Events Booking also applies this requirement during server validation.
3. Enter the rules in **Server Validation Rules**.
4. Enter a clear **Validation Error Message**, then save and test a registration.

The rules use [Valitron](https://github.com/vlucas/valitron#built-in-validation-rules). Separate rules with `|`. Add parameters after `:`, separated by commas:

`rule1|rule2:param1,param2`

Do not copy the browser's `validate[...]` syntax into **Server Validation Rules**; the two settings use different formats.

## Common Rules

| Rule | Requirement |
| --- | --- |
| `numeric\|min:0` | A number greater than or equal to zero, such as an optional donation. |
| `integer\|min:0\|max:10` | A whole number from 0 to 10, such as a quantity of printed materials. |
| `min:10` | A numeric value greater than or equal to 10. |
| `max:10` | A numeric value smaller than or equal to 10. |
| `length:10` | Exactly 10 characters. |
| `lengthMin:10` | At least 10 characters. |
| `lengthMax:10` | At most 10 characters. |
| `lengthBetween:5,15` | Between 5 and 15 characters, inclusive. |

An optional field can remain empty. Use **Required** when an answer is mandatory rather than relying on a numeric or length rule to require one.

For a **Donation Amount** field, use `numeric|min:0` and a message such as **[FIELD_NAME] must be zero or a positive number.** For an item quantity, use `integer|min:0|max:10` and explain the accepted range in the field's **Description**.

## Custom Error Message

Set **Validation Error Message** to explain how to correct the answer. **[FIELD_NAME]** is replaced with the field's title. For example:

`[FIELD_NAME] must contain between 5 and 15 characters.`

The message is shared by the field's validation errors, so make it consistent with all its rules. Without a custom message, Events Booking displays its standard invalid-field message.

## Build Custom Validators (Developer Task)

Built-in rules are enough for most administrator setups. Ask a developer to add a custom validator when an answer must follow product-specific logic.

1. Create **custom_validator.php** in **components/com_eventbooking/helper** on the installed site.
2. Register the custom rules in that file. The existing example below defines one rule requiring exactly nine bytes and another requiring a value equal to 9. PHP's `strlen` counts bytes, so use an appropriate character-length check if multilingual text must be supported.

```php
<?php
/**
 * @package            Joomla
 * @subpackage         Event Booking
 * @author             Tuan Pham Ngoc
 * @copyright          Copyright (C) 2010 - 2018 Ossolution Team
 * @license            GNU/GPL, see LICENSE.php
 */

defined('_JEXEC') or die;

Valitron\Validator::addRule('my_custom_rule', function($field, $value, array $params, array $fields) {
    if (strlen($value) != 9)
	{
			return false;
	}
	
    return true;
}, 'The field must has exactly 9 characters');

Valitron\Validator::addRule('my_custom_rule2', function($field, $value, array $params, array $fields) {
    if ($value != 9)
	{
			return false;
	}
	
    return true;
}, 'The field must has value = 9');


```

The callback receives these parameters:

- **$field:** the name of the field being validated.
- **$value:** its submitted value.
- **$params:** parameters supplied after the rule name.
- **$fields:** the other submitted field values.

3. Edit the registration field and enter **my_custom_rule** in **Server Validation Rules**, or use **my_custom_rule2** for the second example.
4. Set a clear **Validation Error Message** and test the rule.

See [Adding Custom Validation Rules](https://github.com/vlucas/valitron#adding-custom-validation-rules) for the library's developer reference. Keep a backup of custom validator code when maintaining or updating the site.

## Check the Result

Test values below, at, and above each boundary. Submit the form and check that invalid answers are rejected and valid answers are saved. A browser rule can reject input before PHP runs; when checking the server rule itself, use a test site and a controlled submission that reaches server validation.

For conditional and group member fields, test the forms and member positions where the field is required, optional, or hidden. See [Add New Custom Field](/basic-setup/custom-fields/add-new-custom-field) for those settings.
