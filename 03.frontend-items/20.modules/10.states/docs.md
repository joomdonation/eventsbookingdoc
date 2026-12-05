---
title: States
visible: true
routes:
    default: "/modules/states"
taxonomy:
    category: [docs]
---

The **Events Booking - Events By State** module lists, in alphabetical order, the states (or provinces, or regions) in which you have events. Selecting one opens a search results page with its events.

## Set Up the Module

1. Fill in the **State** of **every** [location](/basic-setup/locations) which has events, and spell each state the same way everywhere. A location without a state is left out of the list, and different spellings appear as different states.
2. Make sure your events have a location.
3. [Create the module](/modules#create-module) **Events Booking - Events By State**.

| Setting | Purpose |
| --- | --- |
| **Number States** | The maximum number of states. The default, 0, shows all. |
| **Show number events** | Show the number of events next to each state. The default is **No**. |
| **Fallback Menu Item** | The results page opens under this menu item. A **Search** menu item works well. See [Shared Settings](/modules#common-settings). |

## Which States Appear

A state is listed when at least one published location in it has a published event which the visitor is allowed to see. When **Hide Past Events** is enabled in Configuration, only events starting today or later count. The module is not displayed if no state qualifies.

To list individual cities, use the [Cities](/modules/cities) module.
