# Full code: Seedance 2.5 Free vs Paid: What One AI Video Really Costs

This video's file, written 2026-12-07 from Dreamina's, Runway's, fal's and BytePlus's own pricing and terms pages, not run and nothing generated. The copyable file in `guide/seedance-github/part-02/` matches this block byte for byte, and `BUILD-PROMPT.md` carries the build prompt above. Save the block as seedance-cost-sheet.md in any text editor.

### seedance-cost-sheet.md
```
# Seedance 2.5 cost sheet: free vs paid, one clip in four places (checked 2026-12-07)

Every rate below was copied from the provider's own page on 2026-12-07. Prices change: open each link and check before you pay. Lines marked "our arithmetic" are our own sums from those rates, not the provider's words. Nothing was signed up for or generated for this sheet. Save it as seedance-cost-sheet.md in any text editor.

## Free on Dreamina

- "US free accounts receive 120 credits each day for creating with available models, including Seedance 2.0 for video" (https://dreamina.capcut.com/ai-video/free-ai-video-credits-limits-exports, page dated 2026-10-22).
- Dreamina's Seedance 2.5 page: "Dreamina provides free daily credits to test out Seedance 2.5 before you commit to a subscription plan." (https://dreamina.capcut.com/seedance/seedance-2-5)
- "Paid plans add watermark-free downloads" (free-credits page above).

## Dreamina credits per second, 720p (https://dreamina.capcut.com/seedance/seedance-price)

| Model | Credits per second (720p) | A free day of 120 credits buys (our arithmetic) |
|---|---|---|
| Seedance 2.5 | 37 | about 3 seconds |
| Seedance 2.0 | 17 | about 7 seconds |
| Seedance 2.0 Fast | 8 | 15 seconds |
| Seedance 2.0 Mini | 5 | 24 seconds |

Other resolutions and Dreamina's minimum clip length weren't listed on the pages we checked. Whether a free account can pick each model wasn't confirmed.

## Dreamina plans (US monthly reference prices, reviewed 2026-11-17; https://dreamina.capcut.com/pricing/dreamina-price)

| Plan | Price a month | Credits a month | Seconds of 2.5 at 720p (our arithmetic) | One 5-second 2.5 clip at 720p (our arithmetic) |
|---|---|---|---|---|
| Basic | USD 15 | 1,575 | about 43 | about $1.76 |
| Standard | USD 36 | 3,885 | 105 | about $1.71 |
| Advanced | USD 79 | 8,645 | about 234 | about $1.69 |
| Advanced, higher credit tier | USD 159 | 17,600 | about 476 | about $1.67 |
| Ultra | USD 520 | 59,000 | about 1,595 | about $1.63 |

- Dreamina: "not a worldwide price list"; local prices, credit selections and taxes can differ.
- Promotion: Basic "$0.29" for the first month for eligible US accounts ("Offer starts October 21, 2026"; https://dreamina.capcut.com/seedance/seedance-2-5-pricing-2026). A promotion, which may have ended when you read this.

## Dreamina unlimited windows (https://dreamina.capcut.com/resource/dreamina-unlimited, page dated 2026-11-20)

| Plan, billing | Seedance 2.5 / 2.0 | Seedance 2.0 Fast / Mini |
|---|---|---|
| Basic, all billing cycles | Not included | Not included |
| Standard monthly | Not included | Not included |
| Standard quarterly / annual | 7 days | 7 days |
| Advanced monthly | Not included | 7 days |
| Advanced quarterly / annual | 14 days | 14 days |
| Ultra monthly | 7 days | 30 days |
| Ultra quarterly | 14 days | 30 days |
| Ultra annual | 30 days | 30 days |

- Seedance 2.5 in these windows: "480p / 720p; up to 1080p on Ultra quarterly / annual", up to 30 seconds. No 4K.
- Dreamina: "Unlimited access gives you room to iterate; it does not guarantee that every generation will match your brief or that all shots can run at once."

## One 5-second Seedance 2.5 clip, four places (checked 2026-12-07)

| Where | 480p | 720p | 4K | Source |
|---|---|---|---|---|
| Dreamina Basic | not listed | about $1.76 (our arithmetic) | not on the unlimited windows | dreamina.capcut.com pages above |
| Runway API | $1.00 | $1.50 | $5.50 | https://dev.runwayml.com/learn/seedance-2-5-api ("A 5-second clip costs 100 credits ($1.00) at 480p, 150 credits ($1.50) at 720p … or 550 credits ($5.50) at 4K"; minimum 80 credits, $0.80, per generation) |
| fal | about $1.10 (our arithmetic: 5 × $0.2205) | about $2.37 (5 × $0.4730) | about $9.20 (5 × $1.840) | https://fal.ai/models/bytedance/seedance-2.5/text-to-video |
| BytePlus ModelArk | $0.514 | $1.156 | $4.568 | https://docs.byteplus.com/docs/en/modelark/model-pricing.md (the page's own 5-second, 16:9 estimates, no video input). "BytePlus is not available in the United States." (https://byteplus.com/en/blog/dreamina-seedance2-5) |

Runway, fal and BytePlus prices are for their APIs, which you use from code.

## Your own clip (fill in)

| | Your numbers |
|---|---|
| Clip length (seconds) | |
| Resolution | |
| Dreamina: seconds × credits per second = credits | |
| Dreamina: credits × (plan price ÷ plan credits) = dollars | |
| Runway: seconds × credits per second, at least 80, × $0.01 | |
| fal: seconds × dollars per second | |
| BytePlus: 5-second estimate × seconds ÷ 5 (not in the US) | |
| Date you checked these rates | |

Check it: before you press Generate, Dreamina shows the credit cost. Five seconds of Seedance 2.5 at 720p should show 185 credits at the listed rate.

## Who owns the clip, and what happens to uploads (each service's own words)

- Dreamina Terms of Service (general version, last updated 2026-01-22; https://dreamina.capcut.com/clause/dreamina-terms-of-service): "you own the Inputs you upload, and the Outputs generated in response", if you comply with the Terms; you grant Dreamina a "perpetual, irrevocable, worldwide, non-exclusive, transferrable, no-charge, royalty-free, and sub-licensable" licence to use them; "Our Services are generally provided for private, non-commercial use."
- Dreamina Privacy Policy (general version, last updated 2026-04-30; https://dreamina.capcut.com/clause/dreamina-privacy-policy): uses data "to train and improve our technology, such as our machine learning models and algorithms".
- Dreamina pricing page: "A paid subscription does not by itself clear third-party rights."
- The US versions of Dreamina's terms and privacy policy didn't open for us. Check the terms for your plan.
- Runway Terms of Use (last updated 2026-10-23; https://runwayml.com/terms-of-use): "The Company does not claim ownership of any of your Inputs or Outputs. Subject to your compliance with the Agreement, the Company does not restrict your commercial use of your Outputs. You acknowledge that Inputs and Outputs may be used by the Company to train and improve its AI models".
- fal Terms of Service (last updated 2026-09-08; https://fal.ai/terms): "Customer owns and retains all right, title, and interest in and to the Customer Input"; fal gets a licence to it "to provide the Services"; "Output Content may not be unique across users". The terms don't say who owns the output.
- BytePlus: its terms weren't checked for this sheet.
```
