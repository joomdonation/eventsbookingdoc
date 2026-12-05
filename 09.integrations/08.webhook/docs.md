---
title: Webhook
visible: true
published: true
media_order: 'eventbooking_webhook.png,event_webhook_settings.png'
routes:
    default: "/integrations/webhook"
    aliases:
        - "/plugins/webhook"
taxonomy:
    category: [docs]
---

**Events Booking - Webhook** sends registration and event data to a URL of your choice in a POST request, so that another system can process it. Your developer or the receiving service must provide an endpoint which accepts this data.

## Set Up The Plugin

Go to **System -> Plugins**, open **Events Booking - Webhook**, configure it, and enable it.

| Setting | Purpose |
| --- | --- |
| **Default URL** | URL which receives the data. Each event can use its own URL instead. |
| **Content Type** | Send the data as **application/json** (default) or **application/x-www-form-urlencoded** (key and value pairs). |
| **Send Webhook For Pending Registration** | Also send pending offline payment registrations when they are submitted. Default **No**. |
| **Show On Frontend** | Show the webhook tab on the frontend event submission form. Default **No**. |
| **HTTP Headers** | Extra headers, for example the authentication header required by the receiving system. |
| **Fields Mapping** | Rename a field before sending, for example **Original Field Name** `first_name` to **New Field Name** `firstname`. |
| **Additional Data** | Extra fields and fixed values to include, for example an API key. |

![eventbooking_webhook](eventbooking_webhook.png "eventbooking_webhook")

## Enable It For Each Event

The webhook is disabled for events until you turn it on. Edit the event, open the **Webhook Settings** tab, and set **Enable** to **Yes**. Optionally enter a **URL**, which overrides **Default URL**. If neither URL is set, nothing is sent.

![event_webhook_settings](event_webhook_settings.png "event_webhook_settings")

## When Data Is Sent

- When a registration becomes **paid**, including free registrations which are confirmed immediately.
- With **Send Webhook For Pending Registration** set to **Yes**, also when an offline payment or pending free registration is submitted. The same registration is then sent again when it is marked paid, and the receiving system should use `id` to recognise it. Waiting list entries are also sent with this option; check the `published` value (0 pending, 1 paid, 3 waiting list).
- A group registration submitted on the frontend sends the **group billing record** only, not one request per member.
- Cancellations and other later changes are not sent.

The plugin does not retry failed requests or report errors. Test with a registration and confirm that the receiving system accepted it. Because the data includes personal information, use an HTTPS endpoint.

## Data Sent

### Registration Data

- The registration form fields, using their field names, for example `first_name`, `last_name`, `organization`, `address`, `city`, `state`, and your custom fields.
- Registration record: `id`, `event_id`, `user_id`, `group_id`, `number_registrants`, `total_amount`, `discount_amount`, `tax_amount`, `payment_processing_fee`, `amount`, `register_date`, `payment_date`, `payment_method`, `transaction_id`, `published`, `language`, `ticket_number`, `invoice_number`, `tax_rate`, `formatted_invoice_number`, `coupon_id`
- Additional values: `ticket_code`, `register_date_formatted`, `registration_cancel_date_formatted`, `ticket_number_formatted`, `invoice_number_formatted`, `payment_method_name`, `country_code`, `username`, `coupon_code`
- Amounts with currency: `total_amount_with_current_formatted`, `discount_amount_with_current_formatted`, `tax_amount_with_current_formatted`, `payment_processing_fee_with_current_formatted`, `amount_with_current_formatted`
- Formatted amounts without currency: `total_amount_formatted`, `discount_amount_formatted`, `tax_amount_formatted`, `payment_processing_fee_formatted`, `amount_formatted`

`payment_method` contains the payment method's title; `payment_method_name` contains its plugin name.

### Event Data

- `event_id`, `event_title`, `registered_event_title`, `alias`, `short_description`, `description`, `price_text`, `individual_price`
- `event_date`, `event_date_date`, `event_date_time`, `event_day`, `event_month`, `event_year`, `event_month_short`, `event_month_number`
- `event_end_date`, `event_end_date_date`, `event_end_date_time`
- `enable_cancel_registration`, `cancel_before_date`, `cut_off_date`
- `event_capacity`, `WAITING_LIST_QUANTITY`, and, when available, `total_registrants` and `available_place`
- `location_name_address`, `location_name`, `location_city`, `location_state`, `location_address`, `location_description`, `location_image`
- Event custom fields, using the field name in UPPERCASE
- `speakers` (all names), plus one `speaker_ID` field per speaker
- `main_category_id`, `main_category_name`, `main_category_description`, `category_name`
- `event_creator_id`, `event_creator_name`, `event_creator_username`, `event_creator_email`
