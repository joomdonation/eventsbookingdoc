---
title: 'Enable Captcha'
routes:
    default: "/features/privacy-registration-protection/captcha"
    aliases:
        - "/basic-setup/enable-captcha"
taxonomy:
    category: [docs]
---

CAPTCHA helps reduce automated submissions to registration, frontend event submission, and invitation forms. Events Booking uses the CAPTCHA plugin selected in Joomla's Global Configuration.

## Enable CAPTCHA

1. Install a CAPTCHA plugin compatible with your Joomla version and configure it under **System -> Plugins**. Follow that plugin's instructions for any provider account or site keys.
2. Go to **System -> Global Configuration -> Site** and select the plugin in **Default Captcha**, then save.
3. Go to **Events Booking -> Configuration**, set **Enable Captcha** to **Yes**, and save.

See Joomla's [CAPTCHA documentation](https://manual.joomla.org/docs/next/general-concepts/forms-fields/standard-fields/captcha/) for how installed plugins provide CAPTCHA to forms. Available plugins vary with Joomla version; do not assume a reCAPTCHA plugin is already installed.

The [JD Captcha plugin](https://joomdonation.com/joomla-extensions/jd-captcha.html) is another option for Events Booking sites. Configure the chosen plugin before enabling CAPTCHA in Events Booking.

## Check Every Registration Workflow

Test while logged out or using an ordinary customer account. Users with administrator permission for Events Booking bypass its CAPTCHA, so testing only as a Super User can hide the result.

1. Open an individual registration form and complete a test submission.
2. If you offer group registration, test all steps and the final submission, including returning to an earlier step.
3. If you use shopping cart checkout, test that form too.
4. Check frontend event submission, the invitation form, and the balance or requested payment forms if those features are available on your site.

Confirm that the challenge appears or initializes as expected and that invalid/uncompleted challenges are rejected. Invisible CAPTCHA may not show a traditional image or checkbox.

## Troubleshooting

If Events Booking reports that CAPTCHA is not activated, check the plugin's enabled status and Joomla's **Default Captcha** selection. Also check any provider keys and permitted domains required by your plugin.

Group registration loads parts of the form dynamically, so CAPTCHA plugins must work with that workflow. Some reCAPTCHA v3 and hCaptcha plugins have compatibility limitations with multi-step group forms. Verify your particular plugin and version with the full group registration test before using it on the live form. If validation fails after moving between steps, check the browser console and test a supported alternative.
