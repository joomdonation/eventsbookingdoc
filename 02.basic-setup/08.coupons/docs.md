---
title: Coupons
taxonomy:
    category:
        - docs
media_order: 'coupon-csv.png,coupons-management.png,add-new-coupon.png,batch-coupons-generation.png'
---

Coupons let registrants enter a code to receive a discount when booking an event. Use them for promotions, discounts for selected customers, or vouchers with a balance that can be spent across several registrations.

A coupon can offer a percentage discount, a fixed amount, or a voucher balance. You can assign it to events or categories and limit who can use it, when it is valid, and how often it can be used.

To open the Coupons management page, go to **Events Booking -> Coupons -> Coupons**.

![coupons-management](coupons-management.png "coupons-management")

## Create and Test a Basic Coupon

### Enable Coupons

1. Go to **Events Booking -> Configuration**.
2. On the **General** tab, set **Enable Coupon** to **Yes** and save.
3. Open the event under **Events Booking -> Events -> Events**. On the **Options** tab, check the **Enable Coupon** selection, change it if needed, and save.

The event setting provides these choices:

| Choice | Result on the event registration forms |
| --- | --- |
| Use Global | Use the global **Enable Coupon** setting. The selection also shows whether the global setting enables or disables coupons. |
| Only Individual Registration | Show the coupon field for individual registration. |
| Only Group Registration | Show the coupon field for group registration. |
| Both Individual and Group Registration | Show the coupon field for both forms. |
| Disable | Hide the coupon field for this event. |

An explicit event choice overrides the global setting. If the **Options** tab or **Enable Coupon** field is hidden, check the backend event form display settings in Configuration.

For individual and group registration, the coupon field is shown only when at least one published, currently valid coupon is available for the event, registration type, and current user. Create the coupon before testing the form. Waiting list forms also require **Enable Coupon For Waiting List** in Configuration.

Shopping cart checkout has different rules; see [Shopping Cart Checkout](#shopping-cart-checkout).

### Add New Coupon

For a simple 10% promotion available to everyone:

1. Open **Events Booking -> Coupons -> Coupons** and click **New**.
2. Enter **WELCOME10** in **Code**.
3. Enter **10** in **Discount** and select **%** beside it.
4. Set **Categories** to **All Categories** and **Events Assignment** to **All Events**.
5. Leave **Times** and **Max Usages Per User** blank or enter **0** for unlimited use. Leave both validity dates empty for no date restriction.
6. Set **Enable Coupon On** to **Both**, leave **User** unselected, and set **Access** to **Public**. Leave the group size and payment amount limits at **0**.
7. Set **Published** to **Yes** and click **Save & Close**.

The registration type and size settings are hidden when shopping cart mode is enabled.

![add-new-coupon](add-new-coupon.png "add-new-coupon")

### Check the Result

1. Open the event's registration form on the frontend as the intended customer, or as a guest for a public promotion.
2. Enter the coupon code and check the recalculated total. With a discountable registration fee of $100 and no other discounts, tax, or fees, **WELCOME10** should reduce the amount to $90.
3. Test a registration that should be rejected by the coupon's restrictions, such as an excluded event or an unsuitable group size.
4. Complete a test booking using your normal test payment workflow. Check the registration and the coupon's **Times Used**. For a voucher, also check **Used Amount** and **Remain Amount**.

Use a separate test coupon when possible. Offline bookings can consume a use before payment is received; see [Usage Limits and Payment Status](#usage-limits-and-payment-status).

## Common Coupon Assignment Setup

**Categories**, **Events Assignment**, and **Events** work together. Selected events extend the category selection; they do not narrow it to events that also belong to those categories. Explicit exclusions take precedence.

| Coupon should apply to | Categories | Events Assignment | Events |
| --- | --- | --- | --- |
| Every event | All Categories | All Events | Not needed |
| Every event except selected events | All Categories | Exclude Selected Events | Select the events to exclude. |
| Events in selected categories only | Select the categories. | All Selected Events | Leave empty. |
| Events in selected categories, with exceptions | Select the categories. | Exclude Selected Events | Select the events to exclude. |
| Specific events only | Leave empty; remove All Categories if selected. | All Selected Events | Select the events to include. |
| Events in selected categories, plus other named events | Select the categories. | All Selected Events | Select the extra events to include. |

For example, select **Workshops** in **Categories** and a particular conference in **Events** with **All Selected Events**. The coupon works for events in Workshops **and** that conference. To omit one workshop instead, use **Exclude Selected Events** and select that workshop.

Keep these rules in mind:

- **All Categories** allows every event unless explicitly excluded. Do not select it when you want an event-only coupon.
- Choosing specific categories with **All Events** is saved as a category-restricted assignment. Use **All Selected Events** explicitly to make your intention clear.
- **Exclude Selected Events** with no categories selected is treated as all categories except the excluded events.
- Category matching includes the event's main category and additional categories, provided the matching category is published. Selecting a parent category does not automatically include its subcategories; select the required categories individually.
- An empty category selection and an empty event selection with **All Selected Events** gives the coupon no eligible events.

## Detailed Coupon Settings

### Code and Discount

| Setting | How to use it |
| --- | --- |
| Code | Enter the code customers will use. Use a distinct code for each coupon, no longer than **20 characters** including any prefix. |
| Discount | Enter the value, then select **%**, the configured currency symbol, or **Voucher**. |
| Categories | Choose eligible categories, **All Categories**, or leave empty for an event-only assignment. |
| Events Assignment | Choose **All Events**, **All Selected Events**, or **Exclude Selected Events** using the scenarios above. |
| Events | Select the included or excluded events. This field appears for **All Selected Events** and **Exclude Selected Events**. |
| Note | Enter an internal note to help identify the promotion or recipient. |
| Published | Set to **Yes** to make the coupon available, subject to its other restrictions. Set to **No** to stop accepting it. |

A **percentage** coupon discounts the discountable fee total. A **fixed-amount** coupon deducts the entered amount, with the scope controlled by **Apply To** for normal individual/group registration. Percentage coupons do not multiply the percentage by the number of people.

The examples below assume four people at $50 each, with no other discounts, tax, or extra fees:

| Discount | Apply To | Coupon discount | Amount after discount |
| --- | --- | --- | --- |
| $10 fixed amount | Each Member | $10 x 4 = $40 | $160 |
| $10 fixed amount | Each Registration | $10 once for the group | $190 |
| 10% | Either choice | 10% of $200 = $20 | $180 |

**Each Member** and **Each Registration** give the same fixed discount for a normal one-person individual registration. When an individual form sells multiple ticket types, **Each Member** applies the fixed discount per selected discountable ticket; **Each Registration** applies it once.

Percentage coupon calculations exclude fees marked as non-discountable. Other discounts, such as early bird or member discounts, can also apply. The coupon percentage is calculated from the discountable fee total, rather than from the amount remaining after those discounts. The combined ordinary discount is capped at the registration fee total before tax and late fees are calculated. Test your actual pricing setup if you combine discounts, custom field fees, or ticket types.

### Voucher Explanation

Choose **Voucher** when the code represents a balance to spend over multiple bookings. **Discount** is the original voucher value; **Used Amount** records the amount spent, and **Remain Amount** shows the difference. The balance fields appear when editing a saved voucher.

For a $100 voucher:

1. A $20 booking leaves $80.
2. A $40 booking leaves $40.
3. A $60 booking uses the remaining $40, leaving $20 to pay.

Voucher credit is applied after ordinary discounts, tax, late fees, and the initial full-payment processing fee calculation. It is not multiplied by **Each Member**. A voucher must still pass its assignment, validity, user, access, and usage restrictions. Leave **Times** at **0** if the balance should remain available across any number of bookings until exhausted.

Balance consumption follows the payment and usage tracking described below. Merely entering the code does not spend the balance.

### Registration Type, Group Size, and Payment Amount

These settings appear when shopping cart mode is disabled:

| Setting | Meaning |
| --- | --- |
| Apply To | For a fixed discount, choose **Each Member** or **Each Registration** as illustrated above. |
| Enable Coupon On | Choose **Individual Registration**, **Group Registration**, or **Both**. This restricts the coupon itself, in addition to the event's coupon field setting. |
| Min Number Registrants | Minimum number of people for a group registration. **0** means no minimum. The boundary is inclusive. |
| Max Number Registrants | Maximum number of people for a group registration. **0** means no maximum. The boundary is inclusive. |
| Min Payment Amount | Minimum registration fee total required before discounts. **0** means no minimum. |
| Max Payment Amount | Maximum registration fee total allowed before discounts. **0** means no maximum. |

Group-size limits are checked by the group registration workflow. They do not restrict a normal individual registration or count tickets selected on an individual ticket-type form. To offer a discount only to groups of four or more, set **Enable Coupon On** to **Group Registration** and **Min Number Registrants** to **4**.

Payment amount limits are inclusive and are checked for individual and group registration. They use the calculated fee total including custom field fees before discounts, later-added tax, late fees, and processing fees. If prices are configured inclusive of tax, the comparison uses that entered price total before conversion to a tax-exclusive amount. These limits do not refer to the deposit or the final amount left to pay.

### Users and Access

| Setting | Meaning |
| --- | --- |
| User | Select a Joomla user to restrict the coupon to that account. The customer must be logged in as that user. Leave unselected for no named-user restriction. |
| Access | Choose a Joomla viewing access level. **Public** allows guests and registered users; a restricted level requires the current user to be authorized for that level. |
| Max Usages Per User | Limit uses by a logged-in Joomla account. **0** means no per-user limit. This is not enforced for guests and is not a limit per email address. |

**User** and **Access** restrictions both apply. Selecting a user does not bypass an incompatible access level. For a promotion restricted to members, use an access level available to those members and test while logged in as a representative member.

The per-user limit counts top-level confirmed registration records and qualifying pending offline records. A group booking counts as one record, rather than one per member. Cart checkout creates a record for each event, so it can count several records toward this limit.

### Usage Limits and Payment Status

| Setting | Meaning |
| --- | --- |
| Times | Overall maximum usage count across customers. Leave blank or enter **0** for unlimited uses. |
| Times Used | The stored overall usage count. Review this before changing a limited-use promotion. |

For standard individual and group bookings, a coupon use is counted per booking, regardless of **Each Member** or the group size. Standard cart checkout counts one overall use for the checkout, even when several events receive a discount.

When a coupon has confirmed registrations or pending offline bookings, its edit form shows a **Usage Statistics** tab. Use the registration ID links there to open the associated bookings.

Core usage and voucher balance tracking is handled by the **Events Booking - System (DO NOT UNPUBLISH)** plugin:

- **Online payment:** the use is counted when payment succeeds. A pending or failed online payment does not reserve a use or spend voucher credit merely because the registration was saved.
- **Offline payment:** the use and voucher spending are recorded when the booking is saved, even while it remains unpaid or pending. Later confirmation does not count the same use again.
- **Cancellation or deletion:** the registration cancellation and deletion workflows restore usage and voucher spending for the main registration record. They do not restore usage separately for individual group members or secondary cart records.
- **Administrator changes:** changing a pending registration to paid triggers payment-success processing. Editing a registration to Cancelled also triggers cancellation processing. Other status changes and refunds should not be assumed to restore coupon usage; check the stored count and balance.

Because online pending registrations do not reserve uses, do not treat **Times** as a guarantee against simultaneous redemptions of the last available use.

### Validity Dates

**Valid From Date** and **Valid To Date** control when customers can use the code, rather than the dates of the events they book. Leave either empty for no restriction at that end.

The coupon edit form accepts dates and times. Both boundaries are inclusive: the coupon is valid when the current time equals the start or end time. Validation compares against the Joomla site's configured time zone.

For example, to end a promotion late on 31 December, set the end to **31 December at 23:59** using the date format shown by your site. The coupon stops at the saved time; this does not automatically extend the boundary to the end of the minute. An end date stored at **00:00:00** expires at the start of that day, rather than at its end. The batch form uses date-only calendars; open generated coupons afterward if you need precise times.

## Shopping Cart Checkout

Shopping cart mode uses one coupon code at checkout and applies it to eligible events in the cart. Categories, event inclusions/exclusions, publication, validity, access, named-user restrictions, overall usage, and available voucher balance still apply.

The checkout coupon field is enabled when at least one cart event has coupons enabled, either explicitly or through the global setting. Any of the event's individual/group enable choices can enable this shared field. Once a code is entered, its assignment determines which cart events receive the discount; the calculation does not recheck each event's **Enable Coupon** choice. Use the coupon's event/category assignment to exclude cart events from a promotion.

| Discount type | Cart behavior |
| --- | --- |
| Percentage | Apply the percentage to the discountable total for each eligible event. |
| Fixed amount | Apply the fixed amount once per eligible event, regardless of its quantity. |
| Voucher | Spend the remaining balance across eligible events in cart order, until the balance is exhausted. |

For example, a $10 fixed coupon applied to two eligible events discounts $20 in total. Booking three places for just one eligible event still gives a $10 discount.

The coupon's **Apply To**, **Enable Coupon On**, group-size limits, and payment amount limits are not applied by the cart fee calculation. These settings are hidden in the coupon form while cart mode is enabled. **Max Usages Per User** is checked for logged-in users, but counts event registration records rather than whole orders.

A recognized code can pass checkout validation without discounting any item if none of the cart events matches its assignment. Always check the total, including a cart mixing eligible and ineligible events.

## Export Coupons

Go to **Events Booking -> Coupons -> Export**, or use **Export Coupons** on the Coupons management page. Clear list filters first if you want the complete list; export uses the list's current filters and exports all matching rows, rather than just the current page.

The file format follows the configured export data format: CSV or XLSX. CSV files use the configured CSV delimiter. Export a small selection to see your installation's current columns.

![Coupons CSV file](coupon-csv.png)

Export includes coupon settings and assignment IDs, but is not a complete voucher backup: **Used Amount** is not included, and validity values are exported as dates without their time component. Record voucher spending and precise validity times separately before migrating.

## Import Coupons

Go to **Events Booking -> Coupons -> Import** to upload a CSV or XLSX file. Use the exact column names in the first row. For CSV, use the site's configured CSV delimiter and quote cells containing lists of IDs, such as `"12,15"` in a comma-separated file.

### Prepare the File

Every imported row needs a nonempty **code** and a nonzero **discount**; rows without either are skipped. Use numeric IDs from the destination site for events, categories, users, and access levels.

| Column | Values and behavior |
| --- | --- |
| id | Leave empty or omit to create a coupon. An existing coupon ID updates that record. Remove IDs when copying coupons to another site. |
| code | Coupon code. Import does not look up or replace an existing coupon by code. |
| discount | Numeric discount or original voucher value, without a currency symbol or percent sign. |
| coupon_type | **0** = percentage; **1** = fixed amount; **2** = voucher. |
| event | Comma-separated event IDs for inclusion. Leave empty when not assigning individual events. See the assignment notes below. |
| category | Comma-separated category IDs. Positive IDs restrict category eligibility. **-1** explicitly represents **All Categories**. |
| times | Overall usage limit; **0** = unlimited. |
| used | Existing overall usage count; use **0** for new, unused coupons. |
| max_usage_per_user | Per-account limit; **0** = unlimited. |
| valid_from / valid_to | Empty for no boundary, or a database-format date such as **2026-12-31**. Use **2026-12-31 23:59:00** when preserving a specific time. |
| apply_to | **0** = Each Member; **1** = Each Registration. Ignored by cart calculations. |
| enable_for | **0** = Both; **1** = Individual Registration; **2** = Group Registration. Ignored by cart calculations. |
| min_number_registrants / max_number_registrants | Group-size limits; **0** = unrestricted. |
| min_payment_amount / max_payment_amount | Fee-total limits; **0** = unrestricted. Ignored by cart calculations. |
| user_id | Joomla user ID; **0** = no named-user restriction. |
| access | Joomla viewing access level ID. If omitted, new coupons default to **1** (normally Public). |
| note | Internal note. |
| published | **1** = published; **0** = unpublished. If omitted, the import defaults to published. |

The standard export contains all the columns above. The coupon table also accepts **used_amount** for voucher spending, although standard export does not include it. Supply it explicitly when transferring a voucher with an existing balance.

### Check Assignments and Existing Codes

The import derives assignment from **event** and **category**; do not expect a separate assignment column to override them.

| Imported assignment | Result |
| --- | --- |
| event empty, category empty | All events. |
| event empty, category contains positive IDs | Events matching the selected categories. |
| event contains positive IDs, category empty | The listed events only. |
| event contains positive IDs, category contains positive IDs | Events matching the categories, plus the listed events. |
| category contains -1 | All categories, so a positive event list does not restrict eligibility. |

For coupons that exclude events, configure **Exclude Selected Events** and select the exclusions in the coupon edit form after importing. Test both an eligible event and an excluded event before distributing the codes.

Review **Categories** explicitly after importing an exclusion coupon, especially when transferring coupons between sites.

Import matches existing records by **id**, not by **code**. Without an ID, importing a code already present creates another coupon with that code. The frontend lookup selects the newest eligible matching record; it does not merge duplicate codes or their usage. Use distinct codes, or retain the correct existing IDs when intentionally updating coupons on the same site.

### Run the Import

1. Go to **Events Booking -> Coupons -> Import**.
2. In **CSV/Excel File**, choose the prepared file.
3. Click **Import Coupons** in the toolbar.
4. Open several imported coupons and check their discount types, assignments, dates, publication, limits, and voucher balances.
5. Test representative codes on the frontend before sharing them.

Import a small sample first. Retain your original file and check the resulting records rather than relying only on the imported count.

## Batch Coupons

Use batch generation to create many codes with the same discount and restrictions, such as one-use codes for a marketing campaign.

Go to **Events Booking -> Coupons -> Batch Generation** to open **Batch Coupons Generation**.

![batch-coupons-generation](batch-coupons-generation.png "batch-coupons-generation")

| Setting | How to use it |
| --- | --- |
| Number Coupons | Enter how many codes to create, such as **100**. |
| Categories / Events Assignment / Events | Assign the generated coupons using the same rules as a manually created coupon. |
| Discount | Enter the value and select **%**, the currency symbol, or **Voucher**. Each generated voucher has its own balance. |
| Characters Set | Characters used for the random part. Leave empty to use **ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789**. |
| Prefix | Optional fixed text added before each random code, such as **SALE-**. |
| Coupon Length | Length of the random part, excluding the prefix. For example, **SALE-** plus a length of **10** produces a 15-character code. |
| Valid From Date / Valid To Date | Optional validity dates. Check the generated end time if the coupon should remain valid throughout its final day. |
| Times | Usage limit for each generated code. Set to **1** for one use per code, or **0** for unlimited use. |
| Apply To / Enable Coupon On | Discount scope and registration types, available outside cart mode. |
| Min Number Registrants / Max Number Registrants | Optional group-size limits, available outside cart mode. |
| Min Payment Amount / Max Payment Amount | Optional fee-total limits, available outside cart mode. |
| Note | An internal note shared by the generated coupons. |
| Published | Choose whether the generated coupons are immediately published. |

Enter a positive **Coupon Length** explicitly. Keep the complete code, including its prefix, within **20 characters**, the coupon code column length in the supplied database schema. Use a sufficiently large character set and length: generation does not check for duplicate codes or retry collisions.

Click **Generate Coupons**, then review the generated records under **Events Booking -> Coupons -> Coupons**. Export them if you need a list to distribute. The batch form does not offer **User**, **Access**, or **Max Usages Per User**; edit individual coupons afterward if you need those restrictions.

## Limitations and Troubleshooting

| Problem | What to check |
| --- | --- |
| Coupon field is missing | Check global and event **Enable Coupon**, the registration type, and whether a published, valid coupon is assigned to that event and accessible to the current user. Check the waiting list option if applicable. |
| Code is rejected | Check publication, validity date and time, remaining uses or voucher balance, User, Access, registration type, group size, payment amount limits, and per-user usage. |
| Coupon works for too many events | Remove **All Categories** for an event-only coupon. Remember that selected events extend category eligibility. In a cart, use explicit coupon assignments rather than relying on each event's coupon field setting. |
| Discount differs from the expected amount | Check fixed amount versus percentage, Each Member versus Each Registration, non-discountable fees or tickets, other discounts, taxes, and the different cart rules. |
| Usage or voucher balance differs after cancellation | Check whether the main registration was cancelled through the registration cancellation workflow. Secondary cart records and individual group members do not restore usage separately. Review the balance manually if needed. |
| Imported coupons have unexpected eligibility | Check event and category IDs on the destination site, duplicate codes, retained IDs, and any exclusions that need to be configured after import. |
