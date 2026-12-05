---
title: 'Content Restriction'
routes:
    default: "/features/users-access/content-restriction"
    aliases:
        - "/plugins/content-restriction"
taxonomy:
    category: [docs]
---

Use **Content - Events Booking Content Restriction** to show part of an article only to people registered for particular events, for example download links for attendees. It also works on other pages which run Joomla content plugins, such as K2 items.

1. Go to **System -> Plugins** and enable **Content - Events Booking Content Restriction**.
2. Surround the restricted text with the tags:

```
{ebrestriction ids="1,2,4,5"}The restricted text goes here{/ebrestriction}
```

This shows the text to a signed-in user who has a registration for event 1, 2, 4, **or** 5. To allow anyone with a registration for any event, use:

```
{ebrestriction ids="*"}The restricted text goes here{/ebrestriction}
```

If you put the tag in an event's own description, `ids="0"` means "the event being viewed" on its details page, provided content plugins run on that description.

## Who Can See The Text

| Visitor | Result for `ids="1,2"` |
| --- | --- |
| Not signed in | Hidden |
| Signed in, paid registration for event 2 | Shown |
| Signed in, pending or waiting list registration only | Hidden |
| Signed in, paid registration for event 3 only | Hidden |
| Creator of event 1 or 2 | Shown |

The registration must be **paid** and linked to the user's account. Check-in is not required. Hidden text is removed without a replacement message, so add an explanation outside the tags if needed.

The restriction covers only the text on the page. Protect linked files separately. Test while signed out, with a registered user, and with an unregistered user.
