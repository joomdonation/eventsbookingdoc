---
title: Translation

media_order: eventsbooking-translation.png
routes:
    default: "/features/language-wording/translation"
    aliases:
        - "/basic-setup/Translation"
        - "/basic-setup/translation"
taxonomy:
    category: [docs]
---

Use **Translation** to change Events Booking's interface labels, buttons, validation messages, and other language strings. You can customize wording in English or translate it into another installed Joomla language without editing INI files manually.

This screen edits language files. Registration emails, thank-you text, event descriptions, and custom field titles are stored separately; see [Translate Other Content](#translate-other-content).

## Change Existing Wording

1. Go to **Events Booking -> Translation**.
2. In **Select Language**, choose the language to edit.
3. Select the appropriate file:
   - **Frontend Language** for customer-facing wording.
   - **Backend Language** for administrator wording.
   - **Common Language** for wording shared by both areas.
4. Search by the language key or text, edit the **Translation** value, and click **Save**.
5. Open the affected page using that language and check the result.

![Translation management](eventsbooking-translation.png)

For example, to change the privacy policy explanatory text, select **Frontend Language** and search for `EB_AGREE_PRIVACY_POLICY_MESSAGE`.

Keep language keys unchanged. Preserve formatting placeholders such as `%s`, `%d`, and numbered placeholders, as well as any HTML required by the string. The surrounding sentence may be translated, but changing placeholders can break the resulting message.

## Add a Language Item

Add a new item only when a plugin or customization requires a key that is missing:

1. Select the intended language and file first.
2. Click **New Item**.
3. Enter the exact language key in **Key** and its wording in **Translation**.
4. Click **Save**.

Add and save one new item at a time; adding several before saving does not store their keys correctly.

Creating a key alone does not make it appear on a page; the extension or customization must use that key.

## Translate into Another Language

Install the target Joomla language first so it is available in **Select Language**. Then translate each of the three files, saving before changing the file or language selection. English originals are shown alongside the translations, and missing target-language entries are marked with an asterisk.

If a label remains in English, search all three file choices and check that the page is using the language you edited. Plugins with their own language files may require their own translation rather than an Events Booking component string.

The Translation screen writes the selected language file directly. Keep a copy of your customizations before updating language packages or the extension, and check them after updates. For a small site-specific wording override, Joomla's language override facility is another option.

## Translate Other Content

Review the content created in English during installation:

- **Events Booking -> Setup -> Custom Fields:** translate each field's **Title**, description, and any visitor-facing option text. Keep internal field names unchanged, and check integrations before changing stored option values.
- **Events Booking -> Setup -> Emails & Messages:** translate subjects, bodies, registration form messages, and completion messages. Keep supported tags intact.
- Categories, locations, and events: translate their names, descriptions, and event/category message overrides as needed.

For a site offering multiple languages, follow the [Multilingual](/features/language-wording/multilingual) guide for content translations and language-specific setup. Editing an interface file alone does not create a multilingual event catalog.

## Check Saving and Display

After saving, reopen the selected file to confirm the translation was stored. If saving fails, check that the corresponding site or administrator language directory and file are writable by Joomla. Test the frontend while logged out and the administrator area in its selected language, including messages that contain placeholders.
