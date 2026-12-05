---
title: 'Check-in Registrants using QRCODE'
media_order: HandHeldQR-Scanner.png
routes:
    default: "/features/tickets-attendance-documents/check-in-registrants"
    aliases:
        - "/advanced-features/check-in-registrants"
taxonomy:
    category: [docs]
---

Use QR codes to record attendance when registrants arrive. For most sites, start with the built-in browser scanner, which runs on a phone or tablet. A handheld scanner suits a staffed check-in desk. You can also check registrants in manually from [Registrants Management](/registrants-management/checkin-checkout-registrants).

## Before you start

1. Go to **Events Booking -> Configuration** and set **Activate Checkin Registrants** to **Yes**. Registrants Management then shows check-in status and the check-in actions.
2. If you use a mobile app to scan tickets, enter a long random value made of letters and numbers in **Checkin API Key**, and use the same key in the app. A request with the correct key is accepted without a login. If the setting is empty, only logged-in users with the **Front-end Registrants Management** permission can check in registrants by scanning. The built-in and handheld scanner pages work either way, and send the key automatically if you set one.
3. In Events Booking's **Options**, grant your check-in staff's user group the **Front-end Registrants Management** permission. See [permission configuration](/frontend-management/manage-registrants#permission-configuration).
4. Check **Validate Checkin Date**. It is **Yes** by default, and QR check-in is then allowed only from the start of the event's first day to the end of its last day, using your site's time zone.
5. Insert the QR code tag which matches your check-in method.

### Choose the correct QR-code tag

| Tag | Contains | Use with |
| --- | --- | --- |
| **[TICKET_QRCODE]** | A unique code for the registration. | Built-in scanner, handheld scanner, QRCode Plus, and CodeREADr lists. |
| **[QRCODE]** | A link which checks in the registration. | A general QR reader which opens the link in a browser where staff are logged in. |

Add the tag to the **User Email Body**, **Thank you message**, invoice layout, or [PDF ticket layout](/features/tickets-attendance-documents/tickets-pdf), according to how you deliver tickets. You can use **[TICKET_QRCODE]** in an email even if you do not use PDF tickets.

## How it works

The scanner sends the code to your site. Events Booking finds the registration, checks its status and the date, records the check-in, and shows the result.

- An individual registration or group member's code can be checked in once. Scanning it again shows an "already checked in" message.
- A group billing record's code admits one attendee on each successful scan, until the group's number of registrants is reached. If there are member records, each scan also checks in the next member.
- A registration which is not yet paid, for example **Pending**, is still checked in, with a warning that payment is outstanding. Tell your staff how to handle this. Check-in does not change the payment status.
- A cancelled registration, an unknown code, or a scan outside the allowed dates is rejected.

<a id="checkin-registrants-using-built-in-qrcode-scanner"></a>

## Use the built-in browser scanner

This method reads **[TICKET_QRCODE]** without a separate scanner app.

1. Create an Events Booking menu item of type **QRCODE Scanner**. Set its access level so only your check-in staff see it.
2. Optionally set **Checkin Interval**, the number of seconds during which the same code is ignored if scanned again. The default is **15**. Shorten it, for example to **5**, if staff scan one group code several times.
3. On the phone or tablet, log in to the frontend with an account which has the **Front-end Registrants Management** permission and open the menu item.
4. Start scanning, allow camera access, and scan a ticket.
5. Read the result message before admitting the attendee.

If the camera does not open, check that your site uses HTTPS and that the browser is allowed to use the camera.

<a id="checkin-registrants-handheld-scanner"></a>

## Use a handheld scanner

Use a scanner which reads QR codes and types the value like a keyboard. Configure it to send **Enter** after the code.

1. Create an Events Booking menu item of type **Handheld QRCODE Scanner** and restrict it to your check-in staff. You can enter **Intro Text** to show instructions on the page.
2. Log in with the required permission and open the menu item.
3. With the cursor in the input field, scan a **[TICKET_QRCODE]**.
4. Read the result. The field is cleared, ready for the next ticket.

There is no scan interval on this page, so scanning a group code twice admits two attendees.

![Handheld QR-code scanner](HandHeldQR-Scanner.png)

<a id="checkin-registrants-using-qrcode-plus-app"></a>

## Use QRCode Plus

[QRCode Plus](https://apps.apple.com/app/id937791963) is an iPhone and iPad app which can send a scanned code to a URL. Staff do not need to log in to your site. The app has not been updated since 2017, so test it on your devices before you rely on it at an event.

1. Use **[TICKET_QRCODE]** in the ticket or message.
2. Set **Checkin API Key** as described above. This app requires it, because it does not log in to your site. Share the key only with your scanner operators.
3. Configure the app:

| App setting | Value |
| --- | --- |
| **URL** | `https://domain.com/index.php?option=com_eventbooking&task=scan.qr_code_plus&api_key=YOUR_API_KEY` |
| **Method** | **Post** |
| **Key Name** | `code` |

Replace `https://domain.com/` with your site's address, including any subfolder, and `YOUR_API_KEY` with your key. Scan a test ticket and confirm that the check-in appears on your site.

<a id="checkin-registrants-using-codereadr-mobile-app"></a>

## Use an exported list with CodeREADr

[CodeREADr](https://www.codereadr.com/) is an external service which validates scanned codes against a list you import. See its instructions for [importing data](https://www.codereadr.com/knowledgebase/importing-tasks/) and [check-in/check-out](https://www.codereadr.com/knowledgebase/check-in-out/).

1. Enable [PDF tickets](/features/tickets-attendance-documents/tickets-pdf) and include **[TICKET_QRCODE]** in the ticket layout. With PDF tickets enabled, registrant exports can include the ticket code.
2. In **Configuration -> Export Registrants Settings**, review **Export Group Billing Records** and **Export Group Member Records**, so that group contacts are not counted as extra attendees.
3. [Export the registrants](/registrants-management/export-registrants) of your event, and keep only those you want to admit. The ticket code column matches the value in **[TICKET_QRCODE]**.
4. Prepare the file in the format CodeREADr requires, import it, and test it.

Check-ins made against an imported list are not recorded in Events Booking. Use one of the other methods if you need attendance on your site, for example for certificates.

<a id="checkin-registrants-using-qrcode-reader-app"></a>

## Open check-in links with a general QR reader

1. Use **[QRCODE]** in the ticket or message.
2. On the staff member's phone, log in to your site's frontend with a super administrator account, or one with the **Front-end Registrants Management** permission.
3. Scan the ticket with any QR reader and open the link in the same browser.

If **Only Show Registrants Of Event Owner** is enabled, staff other than super administrators can only use these links for events they created. Each scan opens a new page, so this method suits events with few registrants.

## Check-in registrants manually

See [Check-in/Checkout Registrants](/registrants-management/checkin-checkout-registrants) to check in or check out registrants and to filter the list by check-in status.

## Display Registrants Information In Checkin Messages

To change the messages shown after a scan, go to **Events Booking -> Translation**, select **Frontend Language**, and search for the language key:

| Language key | Shown when |
| --- | --- |
| `EB_CHECKED_IN_SUCCESSFULLY` | Check-in succeeded. |
| `EB_CHECKED_IN_REGISTRATION_PENDING` | Check-in succeeded, but the registration is not paid. |
| `EB_REGISTRANT_ALREADY_CHECKED_IN` | The registration was already checked in. |
| `EB_CHECKED_IN_FAIL_REGISTRATION_CANCELLED` | The registration was cancelled. |
| `EB_CHECKED_IN_PAST_EVENT` | The allowed check-in dates have passed. |
| `EB_CHECKED_IN_FUTURE_EVENT` | The allowed check-in dates have not started. |
| `EB_INVALID_TICKET_CODE` | The scanned code does not match any registration. |
| `EB_INVALID_REGISTRATION_RECORD` | The registration record cannot be found. |

When the registration is found, you can use tags such as **[FIRST_NAME]**, **[LAST_NAME]**, and **[EVENT_TITLE]** in the message to help staff identify the attendee. To email attendees after a scan, see [Checked In Notification](/features/tickets-attendance-documents/checked-in-notification).
