---
title: 'Develop Events Booking plugin'
taxonomy:
    category:
        - docs
---

An Events Booking plugin can add settings to an event, display extra information, or run an integration when a registration is stored or paid. These are Joomla plugins in the `eventbooking` group, installed and enabled through Joomla. They are separate from [payment plugins](/developer-documentation/dev-payment-plugin).

The examples below use the event-subscriber structure used by the bundled plugins in Events Booking 5.12.0. For a complete working reference, inspect the installed **Events Booking - Joomla Groups** plugin at `plugins/eventbooking/joomlagroups`: its manifest, `services/provider.php`, and `src/Extension/JoomlaGroups.php` show how the parts fit together.

## Create a plugin

Use a unique plugin element, PHP namespace, and class name. The following minimal example uses `registrationexample`. It provides a handler ready for your integration code; installing it alone does not change registrations.

Create these three files at the root of your plugin package, preserving the subfolders shown, then ZIP the package contents and install it through Joomla. Enable **Events Booking - Registration Example** under **System -> Plugins**.

### registrationexample.xml

```xml
<?xml version="1.0" encoding="utf-8"?>
<extension type="plugin" group="eventbooking" method="upgrade">
    <name>Events Booking - Registration Example</name>
    <author>Your name</author>
    <version>1.0.0</version>
    <description>Example Events Booking registration integration.</description>
    <namespace path="src">Example\Plugin\EventBooking\RegistrationExample</namespace>
    <files>
        <folder plugin="registrationexample">services</folder>
        <folder>src</folder>
    </files>
</extension>
```

### services/provider.php

```php
<?php

defined('_JEXEC') or die;

use Example\Plugin\EventBooking\RegistrationExample\Extension\RegistrationExample;
use Joomla\CMS\Extension\PluginInterface;
use Joomla\CMS\Factory;
use Joomla\CMS\Plugin\PluginHelper;
use Joomla\DI\Container;
use Joomla\DI\ServiceProviderInterface;
use Joomla\Event\DispatcherInterface;

return new class implements ServiceProviderInterface {
    public function register(Container $container)
    {
        $container->set(
            PluginInterface::class,
            function (Container $container) {
                $plugin = new RegistrationExample(
                    $container->get(DispatcherInterface::class),
                    (array) PluginHelper::getPlugin('eventbooking', 'registrationexample')
                );
                $plugin->setApplication(Factory::getApplication());

                return $plugin;
            }
        );
    }
};
```

If your integration needs a database or other service, inject it through the provider as the bundled plugin does. Do not copy services that your plugin does not use.

### src/Extension/RegistrationExample.php

```php
<?php

namespace Example\Plugin\EventBooking\RegistrationExample\Extension;

defined('_JEXEC') or die;

use Joomla\CMS\Plugin\CMSPlugin;
use Joomla\Event\Event;
use Joomla\Event\SubscriberInterface;

final class RegistrationExample extends CMSPlugin implements SubscriberInterface
{
    public static function getSubscribedEvents(): array
    {
        return [
            'onAfterPaymentSuccess' => 'onAfterPaymentSuccess',
        ];
    }

    public function onAfterPaymentSuccess(Event $eventObj): void
    {
        /** @var \EventbookingTableRegistrant $row */
        $row = $eventObj->getArgument('row');
        $registrantId = (int) $row->id;

        // Add your integration action for this registration here.
        // Use $registrantId to identify the registration in your integration.
    }
}
```

Add other event names to `getSubscribedEvents()` and implement the corresponding handlers as needed. Subscriber handlers receive an event object; read named arguments with `getArgument()`. For hooks that display additional content, append a value to the event's `result` argument as described below.

## onEditEvent

Runs when the event add/edit form is prepared. Use it to add an event-specific settings panel.

- Read the event record with `$eventObj->getArgument('item')`.
- Append an array containing `title` and `form` to the event's `result` array. `form` contains the panel's HTML.
- Save your settings through `onAfterSaveEvent`.

For example, add this method to your plugin class and subscribe to `onEditEvent`:

```php
public function onEditEvent(\Joomla\Event\Event $eventObj): void
{
    $row = $eventObj->getArgument('item');
    $results = $eventObj->getArgument('result', []);
    $results[] = [
        'title' => 'Example settings',
        'form' => '<p>Event-specific settings go here.</p>',
    ];
    $eventObj->setArgument('result', $results);
}
```

Escape values inserted into HTML. The bundled Joomla Groups plugin illustrates rendering a separate form layout and storing settings in the event's parameters.

## onAfterSaveEvent

Runs after an event is saved. Read these arguments from the event object:

| Argument | Value |
| --- | --- |
| `row` | `EventbookingTableEvent` record that was saved |
| `data` | Array of submitted event data |
| `isNew` | Whether this was a new event |

For example, `$data = $eventObj->getArgument('data');`. Validate your plugin's submitted settings before storing them. Updating a table object's properties in this handler does not by itself save those changes; the bundled Joomla Groups handler calls `store()` after updating its parameters.

## onAfterStoreRegistrant

Runs after a registration record has been stored, before its payment processing. Use it for actions that should happen at submission, including registrations that may remain **Pending**. Use `onAfterPaymentSuccess` for actions that require payment or approval processing.

Read `$row = $eventObj->getArgument('row');`. This is an `EventbookingTableRegistrant`, with core properties such as `id`, `event_id`, `user_id`, `first_name`, `last_name`, `email`, and `payment_method`. A transaction ID may not yet be available at this stage.

For registration Custom Fields, use:

```php
$data = EventbookingHelperRegistration::getRegistrantData($row);
$value = $data['name_of_field'] ?? '';
```

The helper returns values for fields applicable to the registration context. It does not promise that every field configured on the site is present. Replace `name_of_field` with the field's **Name**.

## onAfterPaymentSuccess

Runs during successful payment or registration-approval processing. This includes payment completion, administrator approval of an offline registration, and acceptance of a free registration through the registration flow. It does not mean that every invocation represents a new card transaction.

Read the `row` argument as an `EventbookingTableRegistrant`, as in the example plugin above. Core data is available on the object; use `getRegistrantData()` for registration Custom Fields.

Design external actions so that processing the same registration again does not duplicate an account, order, or notification. Check the individual, group, and cart workflows relevant to your integration; a registration record is not always equivalent to one attendee or an entire cart. Deposit-balance payments have a separate `onDepositPaymentSuccess` event.

## onEventDisplay

Runs while the frontend event details page is prepared. Read the event record with `$eventObj->getArgument('item')`. Append an array with `title` and `form` to the `result` argument, using the same pattern as `onEditEvent`, to display extra information.

The event record includes properties such as `id`, `title`, `main_category_id`, `event_date`, `event_end_date`, and `location_id`. The bundled display plugins provide examples of rendering content for this hook.

## onEditField

Runs when the registration Custom Field add/edit form is prepared. Read the field record with `$eventObj->getArgument('item')`. Append a settings panel containing `title` and `form` to the `result` array, as for `onEditEvent`.

<a id="onaftersavefield"></a>

## onFieldAfterSave

For the current registration Custom Field model, subscribe to **`onFieldAfterSave`**. Read the saved `EventbookingTableField` through `row`, the submitted data through `data`, and the new-record flag through `isNew`.

The event name is `onFieldAfterSave`, not `onAfterSaveField`. Use the current name when adding field-save behavior to a plugin.

<a id="use-to-events-booking-code-from-outside"></a>

## Use Events Booking Code from Other Extensions

To call Events Booking classes from your own Joomla module or plugin, first load its bootstrap within an initialized Joomla application:

```php
require_once JPATH_ADMINISTRATOR . '/components/com_eventbooking/libraries/rad/bootstrap.php';
```

This is not a standalone PHP entry point. Keep your own access checks and restrict returned data to what the current user is allowed to see.

### Call a frontend model

When explicitly registering a frontend model, use its frontend component path. For example:

```php
JLoader::register(
    'EventbookingModelUpcomingevents',
    JPATH_ROOT . '/components/com_eventbooking/model/upcomingevents.php'
);

/** @var EventbookingModelUpcomingevents $model */
$model = RADModel::getTempInstance(
    'Upcomingevents',
    'EventbookingModel',
    ['table_prefix' => '#__eb_']
);
$model->setState('limit', 5);
$rows = $model->getData();
```

This follows the frontend model pattern used by the bundled event modules. Set the relevant model states and parameters for your intended list. When calling frontend models from the administrator or API application, also account for their frontend parent classes and dependencies; registering one class does not register every frontend class automatically.

### Read registration data and configuration

With a loaded `EventbookingTableRegistrant` object in `$row`:

```php
$data = EventbookingHelperRegistration::getRegistrantData($row);
$firstName = $data['first_name'] ?? '';
$customValue = $data['name_of_field'] ?? '';

$config = EventbookingHelper::getConfig();
$messages = EventbookingHelper::getMessages();
```

Use the current installed method signatures when extending these examples. The bundled plugins also demonstrate check-in, cancellation, and other hooks beyond the selection covered on this page.
