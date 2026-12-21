# Sample client checklist for the document chaser (2026-12-20)

From "How to Make Money with AI Automation: Accounting Firms and Missing Tax Documents (Part 8)" (How to Make Money with AI, Automate a Business).
Everything here is made up: the firm (Juniper Lane Tax), the clients, the e-mails, the employers, banks and lenders, the links and the dates. Save each block as its own file, with the file name shown, in one test folder. A real checklist is tax return information under section 7216 (even the names): it stays on the firm's own computer, and the firm fills it in, not you. This isn't legal advice.

## checklist.csv (one line per client and form; staff set received to yes when the form arrives in the portal)

client_id,client_name,email,form,comes_from,received,upload_link
C001,Dana Ruiz,dana@example.com,W-2,Employer: Harbor Bakery,yes,https://files.juniperlane.example/s/dana-made-up
C001,Dana Ruiz,dana@example.com,1099-INT,Bank: First Maple Bank,no,https://files.juniperlane.example/s/dana-made-up
C002,Sam Okafor,sam@example.com,W-2,Employer: Northgate Clinic,no,https://files.juniperlane.example/s/sam-made-up
C002,Sam Okafor,sam@example.com,1098,Mortgage lender: Cedar Home Loans,no,https://files.juniperlane.example/s/sam-made-up
C003,Lee Park,lee@example.com,1099-NEC,Client: Bright Signs Co.,yes,https://files.juniperlane.example/s/lee-made-up
C003,Lee Park,lee@example.com,1099-INT,Bank: First Maple Bank,yes,https://files.juniperlane.example/s/lee-made-up
C004,Ana Silva,ana@example.com,W-2,Employer: Riverside School District,no,https://files.juniperlane.example/s/ana-made-up

## reminder-log.csv (n8n adds one line per draft it makes)

client_id,draft_date,level
C001,2027-02-15,1
C002,2027-02-08,1
C002,2027-02-15,2
C004,2027-02-01,1
C004,2027-02-08,2
C004,2027-02-15,3

## What the next Monday run (2027-02-22) should give

- Dana Ruiz: draft, level 2 (second reminder): 1099-INT from First Maple Bank.
- Sam Okafor: draft, level 3 (last before a phone call): W-2 from Northgate Clinic, 1098 from Cedar Home Loans.
- Lee Park: nothing (every form received).
- Ana Silva: no draft; on the call list for staff (three reminders already).
