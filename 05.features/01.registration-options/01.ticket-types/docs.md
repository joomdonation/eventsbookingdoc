---
title: 'Ticket Types'
routes:
    default: "/features/registration-options/ticket-types"
    aliases:
        - "/plugins/ticket-types"
taxonomy:
    category: [docs]
---

Use the **Events Booking - Ticket Types** plugin to sell different tickets for one event, such as Standard, VIP, and Student tickets. Each type can have its own price, capacity, and quantity limits. See the [online demo](https://demo.joomdonation.com/eventsbooking/features/advanced-features/multiple-ticket-types) for an example.

## Set Up Ticket Types

1. Go to **System -> Plugins** and enable **Events Booking - Ticket Types**.
2. Edit the plugin if you need optional fields such as discount rules, weight, or minimum quantity (see [Plugin Settings](#plugin-settings)).
3. Add or edit an event and open the **Ticket Types** tab.
4. For each ticket type, enter at least a **Title**. Add the price and other limits you need.
5. Save the event.

![](ticket_types_setup.png)

| Field | Purpose |
| --- | --- |
| **Title** | Name of the ticket type. Rows without a title are not saved. |
| **Price** | Price of one ticket. |
| **Capacity** | Number of tickets of this type available. Leave it empty for no per-type limit; the event capacity still applies. |
| **Max Tickets Per Booking** | Largest quantity of this type in one booking. |
| **Min Tickets Per Booking** | Smallest quantity of this type required in one booking. Optional field; see the note below. |
| **Discount Rules** | Quantity discount for this type. Optional field; see [Discount Rules](#discount-rules). |
| **Weight** | Number of registrants (places) one ticket counts as. The default is 1; a table ticket for 10 people could use 10. Optional field. |
| **Description** | Extra information shown with the ticket type. |
| **Publish Up** / **Publish Down** | Period during which the ticket type is offered. |
| **Access** | Joomla access level which can buy the ticket type. Optional field. |
| **Registered** | Number of tickets already taken (read only). Paid registrations and pending offline payment registrations are counted. |

**Min Tickets Per Booking** makes that ticket type **compulsory**: every booking must include at least that quantity. If fewer places than the minimum remain for it, registration closes for the whole event. Leave it empty unless that is what you want.

Registration also closes when all ticket types are full.

The event's own **Price** is added once to each booking, on top of the ticket prices. Leave it empty or 0 if visitors should only pay for tickets.

## Options For Each Event

The **Ticket Types** tab also has these settings:

- **Collect Members Information:** ask for the details of each ticket holder. The fields come from your group member form, and custom fields can depend on a ticket type.
- **Only Allow Registering For One Ticket Type:** prevent mixing different types in one booking. Buyers can still select more than one ticket of the chosen type.
- **Update Ticket Types Change To Children Events:** shown on a parent event. Keep it on **Yes** to copy ticket type changes to its child events (recurring or [additional dates](/basic-setup/events/additional-dates)). Set it to **No** if the child events have their own ticket settings.

## Number Of Registrants

In **Events Booking -> Configuration -> Themes**, check **Calculate Number Registrants Based on Tickets Quantity**.

- **Yes:** the registration counts as the quantity of each ticket type multiplied by its weight. This total is used against the event capacity.
- **No:** Events Booking does not recalculate the number of registrants from the tickets.

For example, one booking with 2 Standard tickets (weight 1) and 1 Table ticket (weight 10) counts as 12 registrants when the option is **Yes**.

## Registration Workflow

Events with ticket types are displayed with a **Register** button, and the buyer chooses quantities on the registration form. The separate group registration button is not offered. Use **Collect Members Information** if you need the names of ticket holders. Ticket types can also be selected during shopping cart checkout when the cart is enabled.

![](ticket_types_information.png)

![](ticket_type_registrations.png)

To show the available ticket types under events, set **Display Ticket Types** to **Yes** on the **Themes** tab of Configuration.

## Discount Rules

Discount rules reduce the price when someone buys several tickets of the same type. To use them, edit the plugin, set **Enable Discount Rules** to **Yes**, and enter the rules in the **Discount Rules** field of the ticket type.

Write each rule as `quantity:discount`, separate rules with commas, and list them from the **smallest quantity to the largest**.

### Fixed Discount Amount

```
2:5,4:10,6:25
```

| Tickets of this type | Discount on this ticket type |
| --- | --- |
| 1 | None |
| 2 or 3 | 5 |
| 4 or 5 | 10 |
| 6 or more | 25 |

The amount is deducted once from the tickets of that type, not from each ticket.

### Discount By Percent

```
2:5%,4:10%,6:25%
```

Buying 2 or 3 tickets gives 5% off, 4 or 5 tickets gives 10% off, and 6 or more gives 25% off. The percentage applies only to the tickets of that type. Tickets of different types are not added together to reach a quantity.

If you use the shopping cart, place test orders which reach more than one rule and check the total before you publish the event.

## Plugin Settings

| Setting | Default | Purpose |
| --- | --- | --- |
| **Show On Frontend** | No | Show the **Ticket Types** tab on the frontend event submission form. |
| **Default Collect Members Information Status** | No | Initial value of **Collect Members Information** for new events. |
| **Subform Layout** | Repeatable Table | Layout of the ticket type entry form. |
| **Enable Weight** | No | Show the **Weight** field. |
| **Enable Min Tickets Per Booking** | No | Show the **Min Tickets Per Booking** field. |
| **Enable Discount Rules** | No | Show the **Discount Rules** field. |
| **Enable Description** | Yes | Show the **Description** field. |
| **Enable Publish Up** / **Enable Publish Down** | Yes | Show the publishing date fields. |
| **Enable Access** | No | Show the **Access** field. |

## Check The Setup

Open the event on the frontend and check prices and available quantities. Make a test registration, confirm the total (including any discount), and then check the **Registered** count and the number of registrants on the registration record.
