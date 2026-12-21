# Made-up calls and replies for testing (2026-12-20)

From "How to Make Money with AI Automation: Vet Clinics and Missed Calls (Part 7)".
Everything here is made up. Use only these in a test; never a real caller, number, pet or message.

## Calls (what Twilio's Dial and Gather steps report, as fields)

call_id,from,dial_call_status,pressed,expected
C-001,555-0117,no-answer,1,send the one text
C-002,555-0163,busy,1,send the one text
C-003,555-0128,completed,,nothing (the front desk answered)
C-004,555-0171,no-answer,,nothing (the caller didn't press 1)
C-005,555-0190,no-answer,1,nothing (555-0190 is on the opt-out list)
C-006,555-0117,no-answer,1,nothing (already texted today for an earlier call)

## Opt-out list

number,opted_out_at
555-0190,2026-12-02 16:05

## Replies (what lands in the Chatwoot texting inbox)

reply_id,from,text,expected
R-001,555-0117,Do you see cats on Saturdays?,draft from the list as a private note
R-002,555-0163,Can I bring my dog's old vaccine papers to the first visit?,draft from the list as a private note
R-003,555-0117,my dog is bleeding from the paw,urgent: straight to staff; no AI step
R-004,555-0163,How much is a dental cleaning for a large dog?,"if the list has no price, the note says a team member will reply"
R-005,555-0128,STOP,Twilio sends its one confirmation and blocks further texts; n8n only logs the number on the opt-out list; nothing after
R-006,555-0171,She ate some chocolate an hour ago,urgent (poison): straight to staff; no AI step
