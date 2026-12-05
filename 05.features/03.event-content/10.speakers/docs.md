---
title: Speakers
media_order: 'speakers_display.png,speakers.png'
routes:
    default: "/features/event-content/speakers"
    aliases:
        - "/plugins/speakers"
taxonomy:
    category: [docs]
---

Use **Events Booking - Speakers** to add speakers to an event and display them on the event details page. See the **Speakers** section of the [online demo](https://demo.joomdonation.com/eventsbooking/features/advanced-features/agendas-speakers-sponsors).

## Add Speakers

1. Go to **System -> Plugins** and enable **Events Booking - Speakers**.
2. Add or edit an event and open the **Speakers** tab.
3. Add a row for each new speaker and enter **Name**, **Title** (for example, a job title), **Avatar**, **Description**, and **URL** as needed.
4. To reuse people already entered on other events, choose them in **Select Existing Speakers**.
5. Save the event and view its details page.

![speakers](speakers.png "speakers")

![Display Speakers](speakers_display.png)

A speaker entered in the rows belongs to that event, but other events can select them. Removing the row, rather than clearing a selection, deletes the speaker record, so it also disappears from other events which selected it.

## Plugin Settings

- **Thumb Width** and **Thumb Height:** when both are set, avatars are resized when the event is saved.
- **Use HTML editor for description:** replace the plain description box with an editor. Default: **No**.
- **Order Speakers By Name:** sort alphabetically. Default: **No**.
- **Output Position:** **Before register buttons** (default) shows a section on the page; **After register buttons** shows the content below the buttons, in tabs when several plugins use this position.
- **Speakers Layout:** **Default** or **Slider**. The **Slider Settings** and **Responsive Settings** apply to the slider only.
- **Link Target:** open a speaker's URL in the same window or a new one.
- **Show On Frontend:** show the tab on the frontend event submission form. Default: **No**.
- **Enable Setup Speakers For Children Events:** let each child event (recurring or [additional date](/basic-setup/events/additional-dates)) have its own speakers. When it is **No** (default), child events show the parent's speakers.

## Add Social Icons

The demo displays social buttons by using HTML in the speaker description. Enable the HTML editor, switch to its source code view, and adapt this sample. Replace each `#` with the profile URL.

```html
<div class="eb-speaker-desc-text">
Don't be scared of the truth because we need to restart the human foundation in truth
</div>
<div class="card-footer justify-content-center">
	<a href="#" class="btn btn-just-icon eb-btn-twitter btn-round"><i class="fa fa-twitter"></i></a>
	<a href="#" class="btn btn-just-icon eb-btn-facebook btn-round"><i class="fa fa-facebook"></i></a>
	<a href="#" class="btn btn-just-icon eb-btn-google btn-round"><i class="fa fa-google"></i></a>
</div>
```

The following classes can be used for the buttons and icons. The icons require Font Awesome to be available on your site.

| Network | Button class | Icon class |
| --- | --- | --- |
| Facebook | `eb-btn-facebook` | `fa fa-facebook` |
| Twitter | `eb-btn-twitter` | `fa fa-twitter` |
| Google | `eb-btn-google` | `fa fa-google` |
| LinkedIn | `eb-btn-linkedin` | `fa fa-linkedin` |
| Pinterest | `eb-btn-pinterest` | `fa fa-pinterest` |

To display speakers inside an article, use the [Content Speakers](/frontend-items/article-embedding/content-speakers) plugin.
