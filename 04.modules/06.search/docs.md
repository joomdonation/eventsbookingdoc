---
title: Search
media_order: mod_eb_search.png
visible: true
---

Visitors can use this module to find events by category, location, or keyword. To use it, create an instance of **Events Booking - Search Events** and publish it in a module position in your site template.

Follow [Publish a Module](/modules#publish-a-module), then choose which filters visitors need. For example, a workshop catalogue might show category and date filters; a venue-based programme might show locations.

![Events Booking - Search Modules](mod_eb_search.png)
  
## Module Parameters

| Setting | Purpose |
| --- | --- |
| **Category ID** | Enter one category ID to fix searches to that category. When set, the category dropdown is not shown. Leave empty to let visitors choose. |
| **Show Category** | Show or hide the category dropdown when a fixed Category ID is not set. |
| **Categories** | Restrict which categories are offered in that dropdown. This is different from fixing all searches to one Category ID. |
| **Show Location** | Show or hide the location filter. |
| **Show From Date**, **Show To Date** | Offer date-range inputs. |
| **Enable Radius Search** | Offer an address and distance search. Check the site's radius-search configuration and venue coordinates before relying on it. |
| **Radius Options** | Enter the distance choices separated by commas. The distance unit follows the Events Booking radius-search configuration. |
| **Search Result Layout** | Choose **Default Layout**, **Table Layout**, **Timeline Layout**, **Columns Layout**, **Grid Layout**, or **List Layout**. This controls the results page, not the search form. |
| **Search Result Order By**, **Search Result Order Direction** | Choose result ordering, or keep **Default (From Configuration)**. |
| **Module Layout** | Choose **Default Layout** or **Horizontal Layout** for the search form. |
| **Fallback Menu Item** | Select the fallback menu context for the search results, or leave **Use Default**. |

After saving, search for a known published event and check both the results layout and the event link. Test each enabled filter separately before combining them. For radius search, use a known address near a venue and confirm that changing the selected distance gives sensible results.
