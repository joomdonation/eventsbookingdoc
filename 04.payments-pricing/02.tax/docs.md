---
title: Tax
media_order: 'tax-rules.png,tax-rule.png,eu-tax-rules.png'
published: true
routes:
    default: "/payments-pricing/tax"
    aliases:
        - "/basic-setup/tax-rules"
taxonomy:
    category: [docs]
---

Events Booking can calculate tax on event registrations using a rate entered directly on an event or a set of tax rules. Choose the method that matches how you charge tax, then decide whether your event prices include tax.

## Choose a Tax Method

The **Activate Simple Tax** option in **Events Booking -> Configuration**, under **General -> General Settings**, selects the method for the whole site.

| Your requirement | Recommended setup |
| ------ | ----------- |
| Enter a rate directly on each event, or share a rate across a category. | Set **Activate Simple Tax** to **Yes** and use [Simple Tax](#simple-tax). |
| Maintain one rate for the whole site, or choose rates by event, category, registrant country, or state. | Set **Activate Simple Tax** to **No** and use [Tax Rules](#tax-rules). |
| Use the extension's country and VAT-number-based EU setup. | Set **Activate Simple Tax** to **No** and follow [EU VAT Setup](#eu-vat-setup). This uses Tax Rules too. |

These methods are alternatives. When Simple Tax is active, Events Booking uses the event/category rate instead of the Tax Rules list. When Simple Tax is inactive, the Tax Rules list supplies the rate.

Enter percentages as numbers: for example, enter **10** for 10%.

## Simple Tax

Use Simple Tax when the rate depends on the event rather than the registrant's country, state, or VAT number.

1. Open **Events Booking -> Configuration**.
2. Under **General -> General Settings**, set **Activate Simple Tax** to **Yes** and save.
3. Open **Events Booking -> Events**, edit an event, and enter **Tax Rate** on its **Basic Information** tab. The field is available when Simple Tax is active.
4. Save the event and check the tax shown on its registration form.

To share a rate across several events, edit their main category under **Events Booking -> Setup -> Categories** and enter its **Tax Rate** on the **General** tab instead.

Events Booking uses the event's rate when it is **greater than 0**. Otherwise, it uses the main category's rate. Additional categories do not supply the rate.

For example, with a category rate of **10** and an event rate of **15**, registrations for that event use 15%. With an event rate of **0**, they use the category's 10%. **Setting an event's rate to 0 does not make it tax-free if its main category has a positive rate.**

For an event with no tax, both the event rate and its main category's rate must be 0. If you need a shared rate with specific tax-free exceptions, Tax Rules can be easier to maintain.

## Tax Rules

Use Tax Rules to maintain rates centrally, or to select a rate using the registrant's address. First set **Activate Simple Tax** to **No** in Configuration and save.

Go to **Events Booking -> Setup -> Tax Rules**.

![Tax Rules management](tax-rules.png)

### Create a Tax Rule

1. Click **New** in the toolbar.
2. Choose the rule's scope using **Category** or **Event**. For a category rule, leave **Event** set to **All**. For an event rule, leave **Category** set to **All**.
3. Select **Country** and **State**, or leave them set to **All** for a general rule.
4. Enter **Tax Rate** and set **Published** to **Yes**.
5. Click **Save & Close**.

![Tax Rule form](tax-rule.png)

| Property | Description |
| ------ | ----------- |
| Category | Choose the event's main category, or **All**. A rule for a category does not automatically cover its subcategories. |
| Event | Choose one event, or **All**. |
| Country | Choose the registrant's country, or **All**. This refers to the country on the registration form, rather than the event location. |
| State | Choose the registrant's state, or **All** to apply across the country. Select the country that corresponds to the state. The state selector includes states for the United States, Canada, India, and Spain. |
| Tax Rate | Enter the percentage to charge. A matching rule with rate **0** applies no tax. |
| VIES Reg | Appears when **Default Country** is a supported EU country and **VAT Number Field** is configured. For the all-category/all-event EU rules, **Yes** selects registrations with a validated VAT number; **No** selects those without one. See [EU VAT Setup](#eu-vat-setup). |
| Published | Only published rules participate in tax calculations. |

### How a Rule Is Selected

Events Booking selects one matching rate; it does not add matching rules together.

**If there is only one published rule, its rate is used for all events and registrants.** To restrict a rate to a particular event, category, or country, create a general fallback rule as well, even when that fallback has a rate of 0.

With multiple published rules, Events Booking checks these groups in order:

1. Rules for the event.
2. Rules for the event's main category.
3. General rules with both **Category** and **Event** set to **All**.

Within each group, it looks for a matching country and state first, then a matching country with **State** set to **All**, then a rule for **All** countries. If the group has no match, it continues to the next group. If no rule matches, the rate is 0.

An event rule for **All** countries therefore takes priority over a general rule for a specific country. Avoid duplicate rules with the same scope, country, state, and VAT status.

For country-based rules, publish the core **country** registration field and make it required. For state-based rules, also publish and require the core **state** field. Check their assignment to the events and registration forms you use. If no country is supplied, tax calculations use **Default Country** from Configuration; an omitted state cannot match a specific-state rule.

### Common Setups

The following examples assume the EU VAT setup is not in use. Leave unspecified selectors set to **All** and publish each rule.

| Requirement | Rules to create |
| ------ | ----------- |
| One rate for the entire site | One general rule with the required rate. |
| One rate per category | A rule for each main category, plus a general fallback rule. |
| A general rate with a different rate for one event | A general rule and an event-specific rule. Use rate **0** on the event rule for a tax-free exception. |
| A rate for one country only | A country-specific rule and a general rule with rate **0**. |
| A country rate with a different rate for one state | A rule for the country with **State** set to **All**, plus a rule for that country and the specific state. Add a general fallback for other countries if needed. |

To turn off tax in Tax Rules mode, unpublish all tax rules. In Simple Tax mode, set the event and main-category rates to 0 instead.

## Prices With or Without Tax

In **Events Booking -> Configuration -> General -> Registration Settings**, review these settings before entering prices:

| Setting | Purpose |
| ------ | ----------- |
| Show Price Including Tax | Controls tax-inclusive price display on event list and detail pages. Enable it if visitors should see prices including tax before opening the registration form. |
| Setup Price | Tells Events Booking whether the prices you enter are **Without tax** or **Tax Already Included**. This selector appears when **Show Price Including Tax** is set to **Yes**. The saved choice still applies to calculations while the selector is hidden. |

With **Without tax**, tax is added to the registration price. For example, a price of **100** at **20%** tax gives **20** tax and **120** payable, before discounts or other charges.

With **Tax Already Included**, Events Booking extracts the tax from the entered price. For example, a price of **120** at **20%** tax contains **100** before tax and **20** tax; the payable amount remains **120**, before discounts or other charges.

Tax-inclusive price entry still requires a tax rate. For country-based rules, the final rate depends on the registration details, so the price shown before those details are entered may differ from the final registration calculation. Check the registration form totals as well as the event listing.

## EU VAT Setup

Use this section when you need the extension's built-in country and VAT-number-based setup. The builder creates a starting set of Tax Rules using the country information and rates bundled with your installed version. Review the generated rates and confirm that this setup matches the tax treatment required for your events before accepting registrations.

### Configure the Registration Fields

1. Under **Events Booking -> Setup -> Custom Fields**, publish the core **country** field, make it required, and ensure it appears on the registration forms you use.
2. Create and publish a **Text** custom field for the VAT number. Leave it optional so registrants without a VAT number can register. Assign it to the relevant events and registration forms.
3. Open **Events Booking -> Configuration -> General -> General Settings**. Set **Activate Simple Tax** to **No** and set **Default Country** to your business's home country, which must be a country supported by the EU VAT setup.
4. Open the **EU Tax Rules** tab and configure the following options.
5. Save the configuration before running the builder.

| Setting | Description |
| ------ | ----------- |
| EU VAT Number Validation Provider | Choose **European Union Webservice** or **vatcomply.com API**. Events Booking uses the selected service to validate entered VAT numbers. |
| VAT Number Field | Select the Text custom field created for the VAT number. |
| Hide VAT Number Field For Home Country | Set to **Yes** to hide the VAT field for home-country registrants. The builder creates home-country rules that charge the home-country rate with or without a validated VAT number. |

![EU Tax Rules configuration](eu-tax-rules.png)

### Generate and Review the Rules

**The EU Tax Rules builder deletes all existing tax rules and replaces them with its generated rules.** Back up existing rules before running it. Running it again also removes any adjustments made to the previous set.

While logged in to your Joomla administrator, open the following URL. Replace **https://example.com/administrator** with your site's administrator URL, including any subfolder.

```text
https://example.com/administrator/index.php?option=com_eventbooking&task=tool.build_eu_tax_rules
```

You will return to the **Tax Rules** list. Review the generated countries, rates, and **VIES Reg** values. The builder uses bundled rates; it does not fetch current rates from a tax authority.

With the generated rules unchanged, the intended registration behavior is:

| Registrant | Result |
| ------ | ----------- |
| Home country, with or without a validated VAT number | The generated home-country rate applies. |
| Another country included in the builder, without a VAT number | That country's generated rate applies. |
| Another country included in the builder, with a successfully validated VAT number | No tax applies. |
| A country with no generated rule | No tax applies. |

An entered VAT number must pass validation to qualify for the validated-number treatment. A number that cannot be validated does not receive that treatment.

Keep the generated rules at **All** categories and **All** events for this setup. Event- or category-specific rules take priority and can change the VAT-based result. If you need exceptions, test them with both VAT-registered and non-VAT-registered customers.

## Check Your Setup

Before opening registrations, check a registration with a known price and confirm its tax rate, tax amount, and payable total. Include discounts or additional fees if you use them.

For Tax Rules, also check an event using the general fallback and any event/category overrides. For address-based tax, test different countries and states. For EU VAT, test home-country registration, another supported country with and without a valid VAT number, and a country without a rule.

If you use group registration or the shopping cart, repeat the relevant checks through those forms. Confirm that the required country, state, and VAT fields appear there too.
