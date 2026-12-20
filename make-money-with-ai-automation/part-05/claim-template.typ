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
