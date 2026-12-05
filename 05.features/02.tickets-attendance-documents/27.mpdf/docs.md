---
title: MPDF

published: true
routes:
    default: "/features/tickets-attendance-documents/mpdf"
    aliases:
        - "/plugins/mpdf"
taxonomy:
    category: [docs]
---

Events Booking uses the TCPDF library by default to generate PDFs such as invoices and member cards. The **Events Booking - MPDF** plugin offers an alternative with broader CSS support and more detailed documentation.

## Install And Enable

1. Download the plugin for your Joomla version:
   - Joomla 3 or Joomla 4: [plg_eventbooking_mpdf.zip](https://joomdonation.com/downloads/plg_eventbooking_mpdf.zip)
   - Joomla 5 or Joomla 6: [plg_eventbooking_mpdf_joomla5.zip](https://joomdonation.com/downloads/plg_eventbooking_mpdf_joomla5.zip)
2. Go to **System -> Install -> Extensions** and install the downloaded plugin.
3. Go to **System -> Plugins**, find and enable **Events Booking - MPDF**.
4. Open Events Booking, then select **Tools -> Download MPDF Fonts** to download the fonts which the MPDF library needs. The font files are large, so they are not included in the Events Booking package.
5. Generate a test PDF, such as an invoice or ticket, and check its text and layout.

## Style The PDF Files

MPDF supports CSS well; see the [MPDF CSS documentation](https://mpdf.github.io/css-stylesheets/introduction.html). You can add CSS in two ways.

### Use The PDF CSS Setting

1. Go to **System -> Plugins** and make sure **Editor - CodeMirror** is enabled.
2. Go to **Events Booking -> Configuration -> PDF Settings** and enter your CSS in **PDF CSS**.

### Edit The CSS Files

| File | Applies to |
| --- | --- |
| `plugins/eventbooking/mpdf/css/pdf.css` | Common PDF styles |
| `plugins/eventbooking/mpdf/css/invoice.css` | PDF invoices |
| `plugins/eventbooking/mpdf/css/ticket.css` | PDF tickets |
| `plugins/eventbooking/mpdf/css/certificate.css` | PDF certificates |

Back up changed files before updating the plugin.

## Use A Custom Font

MPDF only includes certain fonts. To use your own TTF fonts:

1. Upload the font files to `plugins/eventbooking/mpdf/mpdf/ttfonts`.
2. Create the file `plugins/eventbooking/mpdf/config.php` with the content below. You can rename `plugins/eventbooking/mpdf/config.php.dist` and adjust it.

```php
<?php
/**
 * @package        Joomla
 * @subpackage     Events Booking
 * @author         Tuan Pham Ngoc
 * @copyright      Copyright (C) 2010 - 2023 Ossolution Team
 * @license        GNU/GPL, see LICENSE.php
 */

defined('_JEXEC') or die;

// This is a sample config.php file which can be used to load custom font into MPDF, see https://mpdf.github.io/fonts-languages/fonts-in-mpdf-7-x.html for documentation
return [
	'fontdata'     => [ // lowercase letters only in font key
		'frutiger' => [
			'R' => 'Frutiger-Normal.ttf',
			'I' => 'FrutigerObl-Normal.ttf',
		],
	],
	'default_font' => 'frutiger',

	// You can also pass following custom config keys with it values to override default settings if needed

	//	'default_font_size' => 10,
	//	'margin_left'       => 0,
	//	'margin_top'        => 0,
	//	'margin_right'      => 0,
	//	'margin_bottom'     => 0,
	//	'margin_footer'     => 0,
];
```

Here, `frutiger` is the font family, `Frutiger-Normal.ttf` is the Regular style, and `FrutigerObl-Normal.ttf` is the Italic style. See the [MPDF font documentation](https://mpdf.github.io/fonts-languages/fonts-in-mpdf-7-x.html) for more detail.

3. If needed, select the font with the CSS [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family) property:

```css
<style>
body
{
 font-family: "Times New Roman";
}   
</style>
```

See [Fix PDF Font](/troubleshootings/fix-pdf-font) if text is not displayed correctly.
