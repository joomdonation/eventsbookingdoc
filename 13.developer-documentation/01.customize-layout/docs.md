---
title: 'Customize Layouts'
taxonomy:
    category:
        - docs
media_order: eventsbooking-custom-css.png
---

Use custom CSS for changes to colors, spacing, and typography. Use a template override when you need to change the HTML or the information displayed in a layout. These options keep your customizations separate from the files replaced by an Events Booking update.

## Customize CSS

1. Go to **Events Booking -> Configuration** and open the **Custom CSS** tab.
2. Enter your CSS and save the configuration.
3. Open the affected frontend page and check the result at desktop and mobile widths.

![eventsbooking-custom-css](eventsbooking-custom-css.png "eventsbooking-custom-css")

The tab uses a code editor when one is available, or a plain text area otherwise. Enabling Joomla's **Editor - CodeMirror** plugin provides a code editor; it is not required to use the tab.

## Customize layout

Create overrides inside the Joomla template used by the affected page. In the examples below, `templates/YOUR_TEMPLATE` means that template's folder, relative to the Joomla site root. Keep the original filenames.

1. Identify the layout that produces the part of the page you want to change.
2. Create its destination folder under `templates/YOUR_TEMPLATE/html/com_eventbooking`.
3. Copy only the PHP files you need to change, using the paths below.
4. Edit the copies and test the affected pages. If a change does not appear, check that the page uses the template and layout you selected.

An Events Booking theme can supply different layouts. When using a theme other than the default theme, check its corresponding files under `components/com_eventbooking/themes/THEME_NAME` before copying the default files.

### Calendar and event pages

| Page or part | Original file under `components/com_eventbooking/themes/default/` | Destination under `templates/YOUR_TEMPLATE/html/com_eventbooking/` |
| --- | --- | --- |
| Calendar | `calendar/default_calendar.php` | `calendar/default_calendar.php` |
| Event lists | `common/events_default_layout.php`, `events_table_layout.php`, `events_timeline_layout.php`, `events_columns_layout.php`, `events_grid_layout.php`, or `events_list_layout.php` | `common/`, with the same filename as the selected layout |
| Event details | `event/default.php` | `event/default.php` |

Choose the event-list file that matches the layout used by your menu item or module. A common layout can affect more than one page, so check other places that use it after changing it.

### Registration forms

Copy the relevant files from `components/com_eventbooking/themes/default/register` to `templates/YOUR_TEMPLATE/html/com_eventbooking/register`.

| Registration form | Starting file | Related files |
| --- | --- | --- |
| Individual registration | `default.php` | Shared `register_*.php` files for individual sections of the form |
| Group registration | `group.php` | `number_members.php`, `group_members.php`, and `group_billing.php` |
| Shopping cart checkout | `cart.php` | `cart_items.php`, `cart_tickets.php`, and the shared form sections used by the checkout |

Start with the file for the affected form and follow its calls to sublayouts. Copy a sublayout only when that part also needs changing. Test the registration workflow you use, including any member-information steps and payment selection.

### Email layouts

For changes to the message wording, use [Emails & Messages](/basic-setup/emails-messages). Use a layout override to change the surrounding HTML or the registration-details presentation.

Copy the relevant files from `components/com_eventbooking/themes/default/emailtemplates` to `templates/YOUR_TEMPLATE/html/com_eventbooking/emailtemplates`.

| Purpose | File |
| --- | --- |
| Shared email wrapper and CSS | `email.php` |
| Individual registration details | `email_individual_detail.php` |
| Group registration details | `email_group_detail.php` |
| Cart registration details | `cart.php` |

Email layouts can include further sublayouts. Check the file you are changing and test a newly generated email for each affected registration type.

### Frontend event submission

Go to **Events Booking -> Configuration** and find **Frontend Event Submission Form Layout** on the **General** tab. The selected layout determines which files to override.

- **Simple**: copy `event/simple.php` from the default theme to `templates/YOUR_TEMPLATE/html/com_eventbooking/event/simple.php`. Copy related sublayouts only if needed.
- **Default**: copy the relevant files from the theme's `event` folder to `templates/YOUR_TEMPLATE/html/com_eventbooking/event`. The main file is `form.php`; sections include `form_general.php`, `form_discount_settings.php`, `form_fields.php`, `form_group_rates.php`, `form_misc.php`, and `form_recurring_settings.php`.

### Maintain overrides after updates

An override continues to use your copied PHP file after the extension is updated. Compare it with the new original when updating Events Booking, and bring across changes needed for compatibility or new features. Keep a backup or version-control history of your customizations.

For changes to PHP behavior rather than presentation, see [Code customization (override)](/developer-documentation/code-customization-override).
