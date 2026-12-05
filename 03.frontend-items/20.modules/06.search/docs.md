---
title: Search
media_order: mod_eb_search.png
visible: true
routes:
    default: "/modules/search"
taxonomy:
    category: [docs]
---

The **Events Booking - Search Events** module displays a search form. Visitors enter a keyword, optionally choose other filters, and see the matching events on a results page. See [Create a Module](/modules#create-module) to add it to your site.

![Events Booking - Search Modules](mod_eb_search.png)

The keyword field is always shown. It searches the event title, short description, description, and event custom fields.

## Search Filters

| Setting | Purpose |
| --- | --- |
| **Show Category** | Show a category dropdown. The default is **Yes**. |
| **Categories** | Limit the categories in the dropdown. Leave it empty to list all. If you select a subcategory, select its parent categories too, otherwise it is not listed. |
| **Category ID** | Enter one category ID to always search in that category. The category dropdown is then hidden. |
| **Show Location** | Show a location dropdown. It lists published locations which have events. The default is **No**. |
| **Show From Date** / **Show To Date** | Let visitors limit results by the event start date. |
| **Enable Radius Search** | Let visitors search around an address, city, or postcode. |
| **Radius Options** | The distances offered, comma separated. The default is `5,10,20,30,50,100,200`. |

## Radius Search

Distances are in kilometers or miles, following **Radius Search Distance** in Configuration. Your event locations need correct coordinates. The address entered by the visitor is looked up using your **Map Provider**; with Google Maps, your API key must be allowed to use the Geocoding API.

## Results and Appearance

| Setting | Purpose |
| --- | --- |
| **Search Result Layout** | **Default**, **Table**, **Timeline**, **Columns**, **Grid**, or **List** layout for the results page. |
| **Search Result Order By** | **Event Title**, **Event Date**, **Ordering**, or the order from Configuration. |
| **Search Result Order Direction** | **ASC**, **DESC**, or the direction from Configuration. |
| **Module Layout** | **Default Layout** stacks the fields, for sidebars. **Horizontal Layout** places them in a row, for wide positions. |
| **Fallback Menu Item** | The results page opens under this menu item. Create a **Search** menu item and select it to control the modules and template style of the results page. |
| **Pre Text** / **Post Text** | Text above and below the form. |

Whether past events appear in the results follows **Hide Past Events** in Configuration.

## Example

For a search bar above your content, set **Module Layout** to **Horizontal Layout**, show the category and location dropdowns, set **Search Result Layout** to **Table Layout**, and publish the module in a wide position.
