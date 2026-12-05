---
media_order: invoice-settings.png
title: "PDF Invoices"
routes:
    default: "/payments-pricing/invoices/pdf-invoices"
    aliases:
        - "/basic-setup/invoice-integration"
taxonomy:
    category: [docs]
---

Events Booking can generate PDF invoices for registrations and attach them to notification emails. Administrators can download invoices from Registrants management, and logged-in customers can download them through a **Registration History** menu item.

## Enable and Design Invoices

1. Go to **Events Booking -> Configuration** and open **Invoice Settings**.
2. Set **Activate Invoice Feature** to **Yes**.
3. Edit **Invoice Format** for individual/group bookings. Replace the sample logo and business details with your own.
4. If you use shopping cart checkout, edit **Invoice Format (Shopping Cart)** as well. A cart invoice covers the checkout rather than producing an invoice for each event record.
5. Choose your numbering and delivery settings, then save.

![Invoice settings](invoice-settings.png)

For group registration, the invoice belongs to the billing registration, not to each separate member record. Waiting list entries do not receive invoices.

## Choose When to Generate and Send Invoices

| Setting | Use |
| --- | --- |
| Always Generate Invoice | Include registrations with no payment amount, such as free bookings. Leave **No** if invoices are only needed for bookings with an amount to pay. |
| Generate Invoice For Paid Registration Only | With **Yes**, pending registrations wait until approval before an invoice is generated. With **No**, an eligible pending booking can have an invoice before payment is confirmed. |
| Send Invoice To Registrants | Attach the invoice to the registrant's registration email when eligible. |
| Send Invoice When Registration Approved | Control attachment of the invoice to the approval email. Useful when offline bookings are approved after payment arrives. |
| Send Invoice To Administrator | Attach a copy to the administrator's notification. |
| Delete Invoice After Sending | Remove the generated PDF after sending. The form defaults to **Yes**; do not assume every sent invoice remains on the server. |

With individual/group registration, **Enable Invoice** on the event's **Options** tab can also turn invoices off for that event.

**Always Generate Invoice** takes precedence over the paid-only restriction. For invoices issued only after payment, leave **Always Generate Invoice** at **No** and set **Generate Invoice For Paid Registration Only** to **Yes**.

Generated files use `media/com_eventbooking/invoices`. If you retain PDFs there, account for them in your backup and access arrangements. Downloads can generate the PDF again; use the invoice controls in Events Booking rather than treating the folder as a complete invoice archive.

## Numbering and Layout

- **Invoice Start Number** controls the first number; the form uses **1** when unset.
- **Invoice Prefix** adds text before the number, such as **IV**. You can include **[YEAR]** or **[YEAR_LAST2_DIGITS]** in it; for example, **IV[YEAR]-**.
- **Invoice Number Length** pads the numeric part with zeros. For example, prefix **IV**, number **1**, and length **4** produce **IV0001**. The form defaults to length **5** when unset.
- **Reset Invoice Number Every Year** controls yearly numbering resets. Review your existing numbering before changing it.
- **Page Orientation** and **Page Format** control the PDF page layout.

For an individual event layout, edit the event and open **Advanced Settings** to change **Invoice Format**. Leave it empty to use the global format. Event invoice options are intended for the single-event registration workflow; cart checkout uses its shared invoice format.

Use **Available Tags** beside the layout editor for the tags supported by that format. The reference below retains commonly used tags. See [Tax](/payments-pricing/tax) for tax setup; adding a tax placeholder to the invoice does not enable tax calculation.

## Check an Invoice

Complete a test paid booking and download its invoice. Check the logo, business information, numbering, totals, tax, and page breaks. Test a pending offline booking before and after approval to verify the timing you chose. Also check a group or shopping cart invoice if those workflows are enabled.

If an invoice is missing, check the activation setting, registration status, amount, event invoice option, and delivery settings. A waiting list entry or separate group member record does not have its own invoice.

## Supported Tags

Use these tags where supported by the selected invoice format. For a cart invoice, use the cart-specific available tags rather than assuming every single-event tag describes the whole order.

### Event Information Tags

- [EVENT_TITLE]
- [EVENT_DATE]
- [EVENT_DATE_DATE] (event date without the time)
- [EVENT_DATE_TIME]
- [EVENT_END_DATE]
- [EVENT_END_DATE_DATE]
- [EVENT_END_DATE_TIME]
- [SHORT_DESCRIPTION]
- [DESCRIPTION]
- [EVENT_CAPACITY]
- [INDIVIDUAL_PRICE]
- [PRICE_TEXT]
- [LOCATION]
- [LOCATION_NAME]

### Registration Information

- [ID] (registration record ID)
- [FIRST_NAME]
- [LAST_NAME]
- [NAME] (first and last names combined)
- To insert a custom field, use [NAME_OF_FIELD_IN_UPPERCASE]. For example, use [REGISTRATION_TYPE] for a field named registration_type.
- [COUPONCODE]
- [USERNAME]
- [USER_ID]
- [NUMBER_REGISTRANTS]
- [GROUP_MEMBERS_NAMES]
- [INVOICE_NUMBER]
- [TOTAL_AMOUNT]
- [DISCOUNT_AMOUNT]
- [TAX_AMOUNT]
- [PAYMENT_PROCESSING_FEE]
- [AMOUNT] (final registration amount after discounts, tax, and other adjustments)
- [DEPOSIT_AMOUNT]
- [DUE_AMOUNT]
- [PAYMENT_METHOD]
- [PAYMENT_DATE]
- [TRANSACTION_ID]
- [REGISTRATION_STATUS]
- [TICKET_TYPES] (if you use the Ticket Types feature)

### Invoice Information

- [INVOICE_NUMBER]
- [INVOICE_DATE]
- [INVOICE_STATUS]
- [ITEM_NAME]
