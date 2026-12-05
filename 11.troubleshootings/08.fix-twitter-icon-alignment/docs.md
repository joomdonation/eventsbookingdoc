---
title: 'Fix twitter share icon alignment'
visible: true
taxonomy:
    category: [docs]
---

If the Twitter share icon is out of alignment with the Facebook share icon on the event details page, go to Events Booking -> Configuration. Add the following CSS on the Custom CSS tab and save.

```css
#rsep_twitter {
margin-top: 4px;
}

