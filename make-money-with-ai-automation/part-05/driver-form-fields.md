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
