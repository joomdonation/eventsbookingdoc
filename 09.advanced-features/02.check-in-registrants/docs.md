---
title: 'Check-in Registrants using QRCODE'
media_order: HandHeldQR-Scanner.png
---

Use QR codes to record attendance when registrants arrive. For most sites, start with the built-in browser scanner; use a handheld scanner when you have a staffed check-in desk. You can also check registrants in manually from [Registrants Management](/registrants-management/checkin-checkout-registrants).

## Before you start

1. Go to **Events Booking -> Configuration** and set **Activate Checkin Registrants** to **Yes** to display attendance information in Registrants Management.
2. Grant the check-in staff's user group **Front-end Registrants Management** permission in Events Booking's **Options**. See [permission configuration](/frontend-management/manage-registrants#permission-configuration).
3. Decide which scanner you will use and insert the matching QR-code tag in the document or message given to registrants.
4. Check **Validate Checkin Date** in Configuration. With validation enabled, check-in is normally allowed from the start of the event's first day to the end of its last day, using your site's timezone. Event-specific check-in start/end settings, when configured, define the permitted window instead.
5. Test an actual registration with the device and account staff will use.

### Choose the correct QR-code tag

| Tag | Contains | Use with |
| --- | --- | --- |
| **[TICKET_QRCODE]** | A unique ticket code. | Built-in browser scanner, handheld scanner, or the QRCode Plus endpoint described below. |
| **[QRCODE]** | A link to check in the registration on your site. | A general QR reader that opens the link in a browser where staff are logged in. |

Add the appropriate tag to **User Email Body**, the **Thank you message**, an invoice layout, or a [PDF ticket layout](/advanced-features/tickets-pdf), according to how you deliver tickets. A raw ticket code and a check-in URL are different: do not substitute one tag for the other when preparing scanner tickets.

## How it works

The scanner reads the code and sends it to your site. Events Booking finds the registration, checks its attendance state and the applicable date window, records the check-in, and displays a result.

- An individual or group member's code checks in that record. Scanning it again displays an already checked-in message.
- A group billing code admits one attendee per successful scan until the group's quantity has been reached. Where member records exist, successive scans check in the next unchecked member.
- A Pending registration can be checked in with a message that payment is still pending. Checking in does not change its payment status. Staff should read the result and follow your admission policy.
- A cancelled registration, an unknown code, or a scan outside the permitted date window produces a corresponding message.

If you need named tickets for each attendee, collect group member information and distribute the member tickets rather than using one group billing code.

<a id="checkin-registrants-using-built-in-qrcode-scanner"></a>

## Use the built-in browser scanner

This method reads **[TICKET_QRCODE]** on your phone or tablet without a separate scanner app.

1. Create an Events Booking menu item of type **QRCODE Scanner**. Restrict its access to the staff who perform check-in.
2. Set **Checkin Interval** if needed. The default is 15 seconds; this prevents the same code from being processed repeatedly within that interval. For example, set it to 5 to shorten the interval between scans of a shared group code.
3. On the device, log in to the frontend using an account with **Front-end Registrants Management** permission and open the scanner menu item.
4. Allow camera access when prompted, then scan a ticket's **[TICKET_QRCODE]**.
5. Read the result before admitting the attendee. Check the registration in Registrants Management to confirm that attendance was recorded.

If the camera does not open, check the browser's camera permissions and that the camera is available to that browser. Use a secure site URL for browser camera access.

<a id="checkin-registrants-handheld-scanner"></a>

## Use a handheld scanner

Use a QR-capable scanner that enters the scanned value as keyboard input. Configure it to send **Enter** after the code.

1. Create an Events Booking menu item of type **Handheld QRCODE Scanner** and restrict it to your check-in staff.
2. Log in with the required permission and open that menu item.
3. Keep the input field focused and scan a **[TICKET_QRCODE]**. Pressing Enter submits the code.
4. Read the result. The field clears and regains focus for the next scan.

![Handheld QR-code scanner](HandHeldQR-Scanner.png)

<a id="checkin-registrants-using-qrcode-plus-app"></a>

## Use QRCode Plus

[QRCode Plus](https://apps.apple.com/app/id937791963) is an optional iPhone/iPad app that can submit a scanned code to a configured URL. Check its availability and test it on your device before choosing it for an event.

1. Use **[TICKET_QRCODE]** in the ticket or message.
2. In **Events Booking -> Configuration**, enter a long random value in **Checkin API Key**. Treat this value as a staff credential and share it only with authorized scanner operators.
3. Configure the app with these values:

| App setting | Value |
| --- | --- |
| **URL** | `https://domain.com/index.php?option=com_eventbooking&task=scan.qr_code_plus&api_key=YOUR_API_KEY` |
| **Method** | **Post** |
| **Key Name** | `code` |

Replace `https://domain.com/` with your site's complete base URL, including any subfolder, and `YOUR_API_KEY` with the configured key. This method authenticates using that key rather than a frontend Joomla login.

Scan a test ticket, inspect the returned message, and confirm the check-in on your site. Keep the same payment and date checks described above in your staff procedure.

<a id="checkin-registrants-using-codereadr-mobile-app"></a>

## Use an exported list with CodeREADr

[CodeREADr](https://www.codereadr.com/) can use an imported database to validate codes. This is an external list-based workflow; use its current [database import instructions](https://www.codereadr.com/knowledgebase/importing-tasks/) and [check-in/out service guide](https://www.codereadr.com/knowledgebase/check-in-out/) to configure its service and app.

Prepare the Events Booking data as follows:

1. Configure [PDF tickets](/advanced-features/tickets-pdf) and include **[TICKET_QRCODE]** in the ticket layout.
2. Select the event in Registrants Management and [export registrants](/registrants-management/export-registrants). Include the ticket code and only the attendee records you intend to admit.
3. For individually named group tickets, review **Export Group Billing Records** and **Export Group Member Records** in **Configuration -> Export Registrants Settings** so billing contacts are not duplicated as attendees.
4. Prepare a CSV file in the format required by CodeREADr and import it there. Use the ticket code value as the value to validate.
5. Test the imported list and duplicate-scan handling before the event.

Importing a list into CodeREADr does not establish synchronization back to Events Booking. If you need attendance shown on your Joomla site, use one of the direct check-in methods above or arrange a separately verified integration.

<a id="checkin-registrants-using-qrcode-reader-app"></a>

## Open check-in links with a general QR reader

Use **[QRCODE]** for this method. A staff member logs in to your site's frontend with registrant management permission, scans the code, and opens its link in that logged-in browser. Events Booking displays the check-in result.

Each scan opens a page, so this method suits occasional check-ins. A reader that only displays the raw code from **[TICKET_QRCODE]** will not open a check-in link.

## Check-in registrants manually

Use the administrator list for manual check-in and check-out, or to verify scan results. See [Check-in/Checkout Registrants](/registrants-management/checkin-checkout-registrants) for the actions and group-record behavior.

## Display Registrants Information In Checkin Messages

To customize the messages, go to **Events Booking -> Translation** and find the relevant language item:

- `EB_INVALID_REGISTRATION_RECORD`
- `EB_REGISTRANT_ALREADY_CHECKED_IN`
- `EB_CHECKED_IN_FAIL_REGISTRATION_CANCELLED`
- `EB_CHECKED_IN_SUCCESSFULLY`
- `EB_CHECKED_IN_REGISTRATION_PENDING`
- `EB_CHECKED_IN_PAST_EVENT`
- `EB_CHECKED_IN_FUTURE_EVENT`

For messages associated with a registration, use relevant registration tags such as **[FIRST_NAME]**, **[LAST_NAME]**, and **[EVENT_TITLE]** to help staff identify the attendee. Keep the result itself clear, especially the distinction between a successful check-in and a payment-pending warning. See [Common Tags](/email-tags/common-tags) for tag descriptions, then test the message with your chosen scanner.
