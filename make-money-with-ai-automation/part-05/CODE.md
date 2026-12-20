# Full code: How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)



### driver-form-fields.md
```
# Driver dock form: XLSForm fields (2026-12-20)

From "How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)" (How to Make Money with AI, Automate a Business).
A template for a made-up carrier, for ODK Collect and ODK Central. Copy each table into a spreadsheet with sheets named survey and choices, and the settings row into a sheet named settings, then upload it to the company's own ODK Central. Test with made-up loads only.

## survey

| type | name | label | appearance | required |
|---|---|---|---|---|
| start | start | | | |
| end | end | | | |
| start-geopoint | dock_location | | | |
| note | privacy_note | This form saves the time and the place when you open it, and your photo. Use it only at the dock, once on arrival and once when leaving. | | |
| select_one event | event | Arriving or leaving? | | yes |
| text | load_number | Load number (from the rate confirmation) | | yes |
| select_one stop | stop_type | Shipper or receiver? | | yes |
| text | facility | Facility name | | yes |
| dateTime | appointment | Appointment time (from the rate confirmation) | | no |
| image | dock_photo | Take a photo of the dock door or the check-in sheet now | new | yes |
| text | note | Anything holding you up? (optional) | | no |

## choices

| list_name | name | label |
|---|---|---|
| event | arrive | Arriving |
| event | leave | Leaving |
| stop | shipper | Shipper (loading) |
| stop | receiver | Receiver (unloading) |

## settings

| form_title | form_id |
|---|---|
| Dock arrival and departure | dock_times |

Notes:
- ODK Collect is an Android app, so drivers need Android phones.
- start, end and start-geopoint are saved by ODK Collect on its own; the driver doesn't see them. ODK's docs warn that start and end rely on the phone's clock, which can be wrong. The photo's own time (ExifTool) comes from the same phone, so the claim also shows when ODK Central got each form (its submission time). If the phone had no signal, Central gets the form later, and only the phone's clock covers that time.
- A photo may carry no saved time or location; the claim then says so.
- appearance "new" hides the Choose Image button, so the photo has to be taken now (ODK's docs).
- The location is saved once, when the form starts, never all day. Tell drivers what is saved before the first use.
```

### rate-confirmation-prompt.md
```
# Rate confirmation prompt for the AI step (2026-12-20)

From "How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)".
Use only with made-up rate confirmations until the owner has approved, in writing, which AI tool may see real ones.

You pull terms out of one rate confirmation for a small trucking company. You copy what it says; you don't work out amounts and you never give legal advice.

The rate confirmation:
{{rate_confirmation_text}}

Return only this JSON, nothing else:
{
  "load_number": "",
  "broker_name": "",
  "stops": [
    {"type": "shipper or receiver", "facility": "", "appointment": "as written"}
  ],
  "detention_paid": "yes | no | not stated",
  "free_time_hours": "as written, or blank",
  "detention_starts": "as written (for example from arrival, check-in or the appointment time), or blank",
  "detention_rate_per_hour": "as written, or blank",
  "detention_cap": "as written, or blank",
  "warning_rule": "any rule about telling the broker, as written, or blank",
  "proof_required": "any proof the broker asks for, as written, or blank",
  "quotes": {"field name": "the exact sentence it came from"},
  "missing": []
}

Rules:
- Copy numbers and words exactly as written; keep the currency and units.
- If something isn't in the text, leave it blank and add its field name to "missing". Never guess and never fill in a usual value.
- If two parts of the text disagree, leave the field blank and add both sentences to "quotes".
- Don't add up hours, multiply rates or say what is owed. The workflow does the sums and the owner checks them.
- Don't write to the broker. A person at the company does that.
```

### claim-template.typ
```
// Detention claim template (Typst), 2026-12-20.
// From "How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)".
// Made-up data only until the owner approves. The owner checks every line against the rate confirmation before sending.
// Make the PDF:  typst compile claim-template.typ claim-4471.pdf --input data=claim-example.json

#let d = json(sys.inputs.at("data", default: "claim-example.json"))

#set page(paper: "us-letter", margin: 2cm)
#set text(size: 11pt)

= Detention claim

*Carrier:* #d.carrier \
*Broker:* #d.broker \
*Load number:* #d.load_number \
*Stop:* #d.stop_type, #d.facility \
*Appointment:* #d.appointment

== Times

#table(
  columns: (auto, auto, auto),
  [*Event*], [*Time*], [*Where the time came from*],
  ..for e in d.events { ([#e.event], [#e.time], [#e.source]) },
)

== Terms in the rate confirmation

*Free time:* #d.free_time \
*Detention starts:* #d.detention_starts \
*Rate:* #d.rate \
*Cap:* #d.cap

== Calculation

*Time at the facility:* #d.time_at_facility \
*Time past free time:* #d.time_past_free_time \
*Amount claimed:* #d.amount \
#d.calc_note

== Photos (attached to the invoice)

#table(
  columns: (auto, auto, auto),
  [*File*], [*Taken (time saved in the photo)*], [*Location saved*],
  ..for p in d.photos { ([#p.file], [#p.taken], [#p.location_saved]) },
)

#v(1em)
#text(size: 9pt)[Prepared from the driver's arrival and leaving forms. The form's time and the photo's time come from the same phone; the time ODK Central received each form is shown beside them as a check. Detention terms are as written in the rate confirmation for this load.]
```

### claim-example.json
```
{
  "carrier": "Cedar Run Trucking (made up)",
  "broker": "Pinegate Logistics (made up)",
  "load_number": "4471",
  "stop_type": "Receiver",
  "facility": "Dock 14, made-up warehouse",
  "appointment": "2026-12-18 8:00 am",
  "events": [
    {"event": "Arrived", "time": "2026-12-18 8:02 am", "source": "form start (phone clock)"},
    {"event": "Arrived", "time": "2026-12-18 8:02 am", "source": "arrival.jpg (time saved in the photo, same phone)"},
    {"event": "Arrived", "time": "2026-12-18 8:03 am", "source": "ODK Central, time the form was received"},
    {"event": "Left", "time": "2026-12-18 1:17 pm", "source": "form start (phone clock)"},
    {"event": "Left", "time": "2026-12-18 1:16 pm", "source": "departure.jpg (time saved in the photo, same phone)"},
    {"event": "Left", "time": "2026-12-18 1:18 pm", "source": "ODK Central, time the form was received"}
  ],
  "free_time": "2 hours (made up)",
  "detention_starts": "from arrival (made up)",
  "rate": "40 USD an hour (made up)",
  "cap": "200 USD (made up)",
  "time_at_facility": "5 h 15 m",
  "time_past_free_time": "3 h 15 m",
  "amount": "130 USD (3.25 h x 40 USD an hour; cap not reached)",
  "calc_note": "Worked out by the workflow's own steps from the form times; the owner checked it against the rate confirmation.",
  "photos": [
    {"file": "arrival.jpg", "taken": "2026-12-18 8:02 am", "location_saved": "yes"},
    {"file": "departure.jpg", "taken": "2026-12-18 1:16 pm", "location_saved": "yes"}
  ]
}
```

### workflow-outline.md
```
# Workflow outline: proof of detention time (2026-12-20)

From "How to Make Money with AI Automation: Trucking Companies and Unpaid Detention Time (Part 5)".
Test with made-up loads only. Every account is the company's own. This isn't legal advice; the rate confirmation decides what's owed.

1. **Driver form (ODK Collect, Android phones).** The fields in driver-form-fields.md, uploaded to the company's own ODK Central. Drivers fill it in once on arrival and once when leaving. Tell them what is saved first.
2. **Rate confirmation in (n8n).** The owner forwards each rate confirmation to a set inbox label or folder. n8n sends it to Claude (a small model such as Claude Haiku, on the company's own paid account; n8n's Anthropic node can analyze a document) with rate-confirmation-prompt.md. Blank fields and anything under "missing" go to the owner to fill in by hand. n8n saves one line per load in the company's sheet. Only the owner's written OK lets real rate confirmations go to Claude.
3. **Watch the free time (n8n Schedule Trigger, every 15 minutes).** n8n asks Central for new forms (OData, filtered on the submission time) with a Central account that is a Project Viewer (sees forms and submissions, can't edit anything). For each arrival: free time ends = the start named in the rate confirmation (arrival, check-in or appointment) + free_time_hours. If the rate confirmation doesn't say when it starts, flag the load for the owner.
4. **Warning (draft, never sent).** Half an hour before free time ends, or at once if the warning_rule asks for something sooner, n8n creates a draft email to the broker (for example Gmail's Draft → Create) with the load number, the arrival time and when free time ends, and emails the owner to check and send it. A phone with no signal sends its form late, so the warning can come late too: the driver still calls the office when held up.
5. **Leaving form → times.** Download the two photos from Central and run ExifTool on them, read-only (for example `exiftool -csv -DateTimeOriginal -GPSPosition arrival.jpg departure.jpg`); a photo may carry no saved time or location. The form's time and the photo's time come from the same phone, so also take the time Central received each form (`__system/submissionDate`). If the phone had signal and the form's time and Central's time differ by more than 10 minutes, flag it for the owner. If the phone was offline, Central's time comes later and only the phone's clock covers that moment: say so on the claim.
6. **Sums (n8n Code node, never the AI).** Time past free time = leaving − start − free time (0 if negative), rounded only as the rate confirmation says. Amount = time past free time × rate, no more than the cap. If detention_paid is "no", stop: there's nothing to claim.
7. **Claim (Typst).** n8n writes the claim data as JSON (see claim-example.json) and the company's computer runs `typst compile claim-template.typ claim-LOAD.pdf --input data=LOAD.json` (LOAD = the load number).
8. **The owner.** Checks the claim against the rate confirmation, attaches the claim and the dock photos (never other photos from the phone) to the invoice, and sends it.
9. **Off switch.** Deactivate the n8n workflow and tell drivers to call in arrivals again. Write this in the hand-over document.

Monthly (the retainer): check a sample of claims against the rate confirmations, update the prompt when a broker's paperwork changes, and fix the steps when the form, email or spreadsheet software changes.
```
