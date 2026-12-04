---
title: 'Solution For Black Template'
media_order: tiny-mce-parameters.png
published: true
---

On a dark template, some older Events Booking layouts can retain light backgrounds or dark heading text. First select the matching **Template Frontend Framework** in [Configuration](/getting-started/configuration#template-frontend-framework).

If the affected layout uses the selectors below, add only the rules it needs under **Events Booking -> Configuration -> Custom CSS**, then test desktop and mobile pages:

```css
#eb-categories .eb-description,
#eb-event-page .eb-description,
#eb-events .eb-description,
#eb-categories .eb-box-heading,
#eb-events .eb-box-heading,
#eb-event-page .eb-box-heading {
    background-color: transparent;
}

#eb-categories .eb-box-heading,
#eb-events .eb-box-heading,
#eb-event-page .eb-box-heading {
    color: #fff;
}
```

These are layout-specific examples. Check contrast and inspect the actual template selectors before applying them. Avoid broad table rules that also change unrelated Joomla pages. See [Customize Layout](/developer-documentation/customize-layout) for the supported customization approaches.
