---
title: 'Export/Import doesn''t work'
visible: true
---

If importing or exporting fails, keep the exact error message and identify whether it concerns the file format, PHP ZIP support, a temporary folder or the data itself.

- For export, try **CSV** under **Events Booking -> Configuration -> Export Data Format**. The current choices are CSV and Excel 2007 (XLSX); the older Excel 2003 option is not available in this version.
- XLSX processing requires PHP ZIP support. If the error mentions `ZipArchive` or ZIP support, ask your hosting provider to enable the ZIP extension for the PHP version serving Joomla. See the [PHP ZIP installation reference](https://www.php.net/manual/en/zip.installation.php).
- Check that Joomla's temporary folder is writable and that the server has storage space. For an import, first try a small file based on the documented template.

See [Import Events](/basic-setup/events/import-events) or [Import Registrants](/registrants-management/import-registrants) for the required columns and matching behavior. Switching formats will not correct invalid IDs, missing required values or incompatible column names.
