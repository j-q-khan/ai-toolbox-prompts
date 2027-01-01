# Full code: AI Dropshipping Product Research: Find a Product and Check the Supplier

Four files from this video: the store ending, the review prompt, the supplier checklist and some extra checks. The checklist is a CSV, which opens in Excel or Google Sheets.

### best-sellers-ending.txt
```
/collections/all?sort_by=best-selling
```

### review-prompt.md
```
I'm choosing a product for a small online store. Below are low-star reviews of a rival product, copied by hand, with the names left out. They are for research only.

1. Give each review one main complaint, and remove duplicates.
2. Group the complaints and count the reviews in each group, biggest first, as a table: complaint, number of reviews, out of how many.
3. Keep product faults (breaks, rusts, wrong size) apart from delivery and seller faults (late, damaged in the post, no reply).
4. For the three biggest product faults, give me one question to ask a supplier in writing and one test I can do on a sample at home.
5. Tell me what these reviews can't show. I only pasted low ones, so don't turn the counts into a share of all buyers.

Use only what's in the reviews. Don't invent a complaint, don't write a review or a customer quote for me, and don't predict sales.

Reviews:
[paste about 20 one to three star reviews here]
```

### supplier-checklist.csv
```
Check,What to ask or do,Norvane Supply (made-up example),Your supplier,Stop if
BEFORE YOU PAY FOR ANYTHING,,,,
Real stock,"Ask for a phone photo of the product beside a piece of paper with today's date",Ask,,They only send the picture from their website
Top complaint,"Ask about the biggest fault in rival reviews. For the rack: what is the metal and is it coated against rust?",Ask,,They won't answer in writing
Price for one,Ask for it in writing,9.00,,It changes each time you ask
Shipping for one,Ask for it in writing and name the country,5.00,,They won't say
Price and shipping together,Add the two lines above and compare this number with other sellers,14.00,,
Packing time,How many days before it leaves?,2 days,,They won't say
Delivery time,How many days after that?,8 to 14 days,,You couldn't tell a customer this honestly
Monthly fee,Do you charge a fee every month to order?,Ask,,"Yes, and it isn't a directory: Shopify says such suppliers likely aren't legitimate"
Who they are,"Is the ""wholesale"" price open to the public?",Ask,,"Yes: Shopify says it's likely another dropshipping business with inflated prices"
Damaged or returned,What do you pay back and who pays the return shipping?,Ask,,They pay back nothing for their own mistakes
Out of stock or new price,How will you tell me and how soon?,Ask,,They won't tell you
Import duty,Who pays it and how much is it on this product?,Ask,,They won't put it in writing
SAFETY AND NAMES (U.S.),,,,
Recalls,"Ask Claude with the recall connector, or search cpsc.gov/Recalls, for the product type and the maker",Look up,,It was recalled
Safety papers,Ask for the test report for this exact product,Ask,,It's for a different product
Brand names,Look for a logo or a brand name on the product and in the photos,None,,It carries someone else's brand
WHEN THE SAMPLE ARRIVES,,,,
Days it took,Count them and compare with what they promised,10 to 16 days promised,,Much later than promised
Same as the photo,"Compare size, color and parts",Check,,It's a different product
Top complaint test,For the rack: leave it wet overnight and look for rust,Check,,It fails
Packing,Is it damaged or is there another shop's leaflet inside?,Check,,It arrives broken
```

### more-product-checks.md
```
# More product checks (not in the video)

Checked January 1, 2027, on each maker's own page. Nothing here was signed up for or run.

- Is it seasonal? Google Trends (https://trends.google.com/trends/): search the product, then click the "Web Search" button above the line graph and choose Google Shopping. A bump at the same time every year means it's seasonal.
- Pinterest Trends shows up to two years of search, save and shopping trends. It needs a Pinterest Business account. https://help.pinterest.com/en/business/article/pinterest-trends
- Who ships to a brand? ImportYeti searches U.S. customs shipment records, and says its core is free. It mostly helps with brands that import by sea: its air records name no product or supplier. It doesn't vet suppliers, and an empty result proves nothing. https://www.importyeti.com/
- Recalls without Claude: search https://www.cpsc.gov/Recalls by category, hazard and date.
- Recall connector in Claude: paste https://cpsc-recalls.caseyjhand.com/mcp . No key is needed. It's an independent project, not the government's, and your searches pass through the maker's server. It covers U.S. consumer products, not food, medicine, cosmetics or cars. Anthropic says free Claude accounts can add one custom connector, and that it hasn't checked these connectors.
- Import duty: https://htsapi.dev/duty-calculator gives a guide, not a ruling, and leaves out some duties and fees. On January 1, 2027 it said its rules ended on December 31, 2026 and gave no total for later entries, so look at the dates on the page first, and ask the supplier in writing.
- Is the name taken? Search the U.S. trademark database before you name a product: https://www.uspto.gov/trademarks/search . A clear search isn't proof.
- Two open-source skills for Claude, supplier-check and review-miner, cover the same ground in more depth. The repo was made in December 2026, so treat its advice as a checklist. https://github.com/ecomhelpclub-byte/dropshipping-skills

General information, not legal or tax advice.
```
