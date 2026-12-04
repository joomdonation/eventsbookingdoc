---
title: 'Code customization (override)'
---

Use code overrides when a configuration option, [layout override](/developer-documentation/customize-layout), or [plugin hook](/developer-documentation/dev-plugin) cannot provide the required change. These overrides extend Events Booking classes while keeping custom files separate from the supplied implementation.

The examples target Events Booking 5.12.0. Keep a copy of your custom files, test on a development site, and compare overridden methods with the new source after each update. Separate files protect your changes from being replaced by an extension update; they do not make copied code automatically compatible with future versions.

## Override static methods (helper methods)

Helper classes are in `components/com_eventbooking/helper`. A helper override is used only where the running code explicitly checks `isMethodOverridden()` or calls `EventbookingHelper::callOverridableHelperMethod()`. Defining a same-named static method is not a universal replacement for every direct call to the original helper.

Before overriding a method, inspect its current definition and the code that calls it. Confirm the override dispatch, exact arguments, defaults, return value, and required validation. For example, `formatCurrency()` explicitly checks `EventbookingHelperOverrideHelper::formatCurrency()`, while several invoice/export calls use the shared dispatch helper. Use the installed source rather than an old list of method signatures.

### File and class names

Create the `override` subfolder under `components/com_eventbooking/helper` and use the original helper filename:

| Original class | Override file, relative to the Joomla root | Override class and parent |
| --- | --- | --- |
| `EventbookingHelper` | `components/com_eventbooking/helper/override/helper.php` | `EventbookingHelperOverrideHelper extends EventbookingHelper` |
| `EventbookingHelperMail` | `components/com_eventbooking/helper/override/mail.php` | `EventbookingHelperOverrideMail extends EventbookingHelperMail` |
| `EventbookingHelperJquery` | `components/com_eventbooking/helper/override/jquery.php` | `EventbookingHelperOverrideJquery extends EventbookingHelperJquery` |
| `EventbookingHelperRegistration` | `components/com_eventbooking/helper/override/registration.php` | `EventbookingHelperOverrideRegistration extends EventbookingHelperRegistration` |
| `EventbookingHelperData` | `components/com_eventbooking/helper/override/data.php` | `EventbookingHelperOverrideData extends EventbookingHelperData` |

Insert **Override** after **EventbookingHelper** and extend the corresponding original class. For example, the starting class in `helper/override/data.php` is:

```php
<?php

defined('_JEXEC') or die;

class EventbookingHelperOverrideData extends EventbookingHelperData
{
    // Add only the supported methods you need to override.
}
```

### Example: currency spacing

The following example adds a space between the currency symbol and amount while retaining the configured decimal separators and symbol position. Save it as `components/com_eventbooking/helper/override/helper.php`:

```php
<?php

defined('_JEXEC') or die;

class EventbookingHelperOverrideHelper extends EventbookingHelper
{
    public static function formatCurrency($amount, $config, $currencySymbol = null)
    {
        $formatted = number_format(
            (float) $amount,
            isset($config->decimals) ? (int) $config->decimals : 2,
            $config->dec_point ?? '.',
            $config->thousands_sep ?? ','
        );
        $symbol = $currencySymbol ?: $config->currency_symbol;

        return $config->currency_position
            ? $formatted . ' ' . $symbol
            : $symbol . ' ' . $formatted;
    }
}
```

When copying another method, preserve its parameter signature and return contract, then make only the intended changes. If the original starts by dispatching back to the override, remove that dispatch block from the copied method. Otherwise it can call itself repeatedly. Calling `parent::method()` is also unsafe when the parent method immediately dispatches back to the override.

The [helper override skeleton](https://github.com/joomdonation/eventbooking-override-skeleton/tree/master/helper/override) shows the naming pattern. Compare any skeleton with your installed source before using it.

## Override method in a controller class

Controller overrides are selected by the Events Booking controller factory for the relevant application.

1. Find the original controller in `components/com_eventbooking/controller` for frontend code, or `administrator/components/com_eventbooking/controller` for administrator code.
2. Create an `override` subfolder there and use the original filename. For the frontend registration controller, create `components/com_eventbooking/controller/override/register.php`.
3. Insert **Override** after **EventbookingController** and extend the original class:

```php
<?php

defined('_JEXEC') or die;

class EventbookingControllerOverrideRegister extends EventbookingControllerRegister
{
    // Add the controller methods you need to customize.
}
```

4. Copy only the required method, keeping its visibility, arguments, permission checks, request-token validation, and return behavior. Test the actual frontend or administrator action that uses it.

Use the [controller skeleton](https://github.com/joomdonation/eventbooking-override-skeleton/blob/master/controller/override/register.php) for the structure, then check the installed controller's current implementation.

## Override method in a model class

Model overrides are selected by the Events Booking model factory.

1. For frontend code, create an `override` folder under `components/com_eventbooking/model`; for administrator code, use `administrator/components/com_eventbooking/model/override`.
2. Match the original filename. For the frontend registration model, create `components/com_eventbooking/model/override/register.php`.
3. Insert **Override** after **EventbookingModel** and extend the original model:

```php
<?php

defined('_JEXEC') or die;

class EventbookingModelOverrideRegister extends EventbookingModelRegister
{
    // Add the model methods you need to customize.
}
```

4. Keep the current method signature and data contract. Check validation, related records, payment processing, and plugin events affected by your change.

See the [model skeleton](https://github.com/joomdonation/eventbooking-override-skeleton/blob/master/model/override/register.php). An empty subclass demonstrates loading; it does not change registration behavior.

## Override method in a view class

Use a view-class override to change the PHP logic preparing a page. Use a [layout override](/developer-documentation/customize-layout) when you only need to change the rendered HTML.

1. Find the original view class, for example `components/com_eventbooking/view/register/html.php`.
2. Create the matching view subfolder under `view/override`, giving `components/com_eventbooking/view/override/register/html.php` in this example. For administrator views, use the corresponding path under `administrator/components/com_eventbooking`.
3. Insert **Override** after **EventbookingView**, keeping the view name and type:

```php
<?php

defined('_JEXEC') or die;

class EventbookingViewOverrideRegisterHtml extends EventbookingViewRegisterHtml
{
    // Add the view methods you need to customize.
}
```

4. Copy only the necessary method and preserve the data expected by the layout. Check that the Events Booking view factory is used by the page you are customizing.

See the [view skeleton](https://github.com/joomdonation/eventbooking-override-skeleton/blob/master/view/override/register/html.php).

## Check and maintain the override

Test the affected page or action with representative data, relevant permissions, and every registration/payment workflow your change touches. Review PHP errors and verify saved records and notifications, not just the page output.

If the change is not used, check the application-specific path, exact filename/class name, parent class, factory or helper dispatch, and PHP cache. Temporarily remove your custom override on the test site to compare it with the supplied behavior.

After updating Events Booking, compare every copied method with the current original and merge necessary changes. Keep customizations narrowly scoped so this review remains manageable.
