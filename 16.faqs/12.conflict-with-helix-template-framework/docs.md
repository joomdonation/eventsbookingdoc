---
title: 'Conflict With Helix Template Framework'
published: true
---

If a toolbar, user selector or date field works under Joomla's standard site template but fails under a Helix-based template, investigate the template's scripts and layout overrides before changing Events Booking code.

1. Confirm **Template Frontend Framework** matches the template under [Events Booking Configuration](/getting-started/configuration#template-frontend-framework).
2. On a test copy, compare the affected page using Joomla's standard site template. Use the same account, permissions and event/registration data.
3. Check for updates to the template and Helix framework, then repeat the test.
4. Give the template provider the affected page, browser error and comparison result. Ask them to review any toolbar, user-field or calendar-field overrides involved.

The [historical Helix toolbar report](https://github.com/JoomShaper/helix-ultimate/issues/243) concerned older Joomla 4/Helix versions. It does not establish that every current Helix template has the same issue.

If testing an override change, back up the file and use a test copy. Avoid deleting template overrides or replacing framework scripts blindly. See [Customize Layout](/developer-documentation/customize-layout) for Events Booking's supported customization approach.
