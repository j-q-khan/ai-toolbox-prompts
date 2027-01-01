# Sources: AI Agent Business: How to Know What to Build Before You Build It

Part 1 of the AI Agent Business series. Checked January 1, 2027.

- Stanford, Data Explorer: https://futureofwork.saltlab.stanford.edu/data-explorer tabs "Occupation Profile" and "Sector Profile"; the two scores are on Sector Profile, "Automation Desire-Capability Landscape", one sector at a time, below the list of jobs; a dot's label gives the job, the task, "Desire" and "Capacity". Page code read, page not used
- Stanford, the chart's own file: https://futureofwork.saltlab.stanford.edu/data/task_desire_capacity.csv 844 tasks; 267 marked "red" (A.I. can, low desire), 364 "green", 107 "orange", 106 "gray". Product questions 2.1 and 4.5, red. Tax preparers' appointments 5.0 and 4.67, green. Secretaries' appointments 2.44 and 4.5, red
- WORKBank, the survey's files: https://huggingface.co/datasets/SALT-NLP/WORKBank 1,500 U.S. workers, 844 tasks, 104 occupations, January to May 2025. Workers asked, counted from the files: product questions 10, tax appointments 5, secretaries' appointments 9. Experts: 2, 3 and 2. No licence found, so it's linked, not copied
- WORKBank code book, the survey question: https://github.com/SALT-NLP/workbank/blob/main/codebook.pdf "If an AI system can do this task for you completely, how much do you want an AI to do it for you?", from 1 (Not at all) to 5 (Entirely)
- O*NET OnLine, Tax Preparers, Details (Updated 2026): https://www.onetonline.org/link/details/13-2082.00 12 tasks; "Schedule appointments with clients" is last for importance, 69 of 100; "Save Table: XLSX CSV" above the tasks; the page opens with 10 of the 12 ("Show all" for the rest), the saved file has all 12
- O*NET licence: https://www.onetcenter.org/license_db.html CC BY 4.0
- onet-match web page: https://huggingface.co/spaces/BenjaminChan12/onet-match "It runs entirely in your browser"; "about 130 MB, cached after the first visit"; "Text you type never leaves your device"; O*NET 31.0 data; "Suggestions only"
- onet-match, v0.3.5 (2026-11-01), MIT: https://github.com/Benjamin-V-Chan/onet-match no advisories, no open issues

Includes information from the O*NET 31.1 Database, U.S. Department of Labor, CC BY 4.0. Scores from Stanford WORKBank are linked, not copied. Not affiliated with any organization named.
