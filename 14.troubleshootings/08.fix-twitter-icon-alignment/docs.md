---
title: 'Fix twitter share icon alignment'
visible: true
---

If your layout includes the legacy `#rsep_twitter` share element and its icon is vertically misaligned, you can adjust it under **Events Booking -> Configuration -> Custom CSS**:

```css
#rsep_twitter {
    margin-top: 4px;
}
```

Check the result on desktop and mobile and adjust the spacing for your template. This selector applies only to layouts that contain that element; it is not a general fix for every social-sharing plugin. See [Customize Layout](/developer-documentation/customize-layout) for customization options.
