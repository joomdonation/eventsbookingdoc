---
title: 'Fix PDF Font'
media_order: tiny-mce-parameters.png
published: true
---

If characters are missing or replaced in PDF invoices, tickets or certificates, choose a font that contains the characters used in your language.

1. Open **Events Booking -> Configuration -> PDF Settings** and review **PDF Font**.
2. For the standard TCPDF renderer, test an available Unicode font such as **freesans** or **dejavuserif**, then generate a new sample document containing the affected characters.
3. If the required TCPDF fonts are unavailable, the following administrator tool downloads the additional font package. Replace the domain/administrator path and open it while logged in:

```text
https://domain.com/administrator/index.php?option=com_eventbooking&task=tool.download_and_set_font
```

Select the font again after the download and test the resulting PDF. Font coverage varies; a Unicode font does not guarantee every writing system.

If you enabled the [mPDF plugin](/plugins/mpdf), use its renderer-specific font setup instead of assuming the TCPDF download configures mPDF. Include the renderer, selected font and a sample of the affected text when requesting support.
