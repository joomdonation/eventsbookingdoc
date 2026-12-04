---
title: 'Google Map Error & Solution'
---

If a Google map is darkened, displays an error or shows a development watermark, check the API setup before changing event data.

1. In **Events Booking -> Configuration**, review **Map Provider** and **Google Map API Key**. Use a key for your own Google Cloud project.
2. Confirm that the project has billing enabled and that the Maps JavaScript API is enabled. Check that the key's website restrictions allow your site's actual domain.
3. Open the affected page and inspect the browser console for the exact Google error. Follow Google's [Maps JavaScript API troubleshooting guide](https://developers.google.com/maps/documentation/javascript/troubleshooting).
4. Test both the frontend map and the location-editing workflow you use. They can require different API permissions.

Google Maps usage and charges depend on the enabled services and current pricing. Review [Google Maps Platform pricing](https://mapsplatform.google.com/pricing/); do not assume a fixed monthly credit or a guaranteed number of free loads.

If your site does not need Google Maps, choose **OpenStreetMap** as **Map Provider** and test the map again. See [Locations](/basic-setup/locations) for provider and venue setup.
