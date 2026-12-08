# Checking AI numbers in a spreadsheet (checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as checking-ai-numbers.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

## What the makers say about their own output
- Microsoft: "The responses that generative AI produces aren't guaranteed to be 100% factual." https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy
- OpenAI, ChatGPT for Excel and Google Sheets: "Outputs may be incomplete or incorrect." and "For important work, duplicate the file first so you can revert if needed." https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets
- Anthropic, Claude for Excel: not recommended for "Audit-critical calculations without verification." https://claude.com/docs/office-agents/excel

## What the professional bodies say
- ACCA (a professional body for accountants), The agentic shift, December 2026, Alistair Brisbourne: "Human judgement makes it safe to use." https://www.accaglobal.com/pk/en/news/2026/December/human-judgement-must-lead-as-ai-agents-move-into-finance--says-a.html
- ICAEW (the Institute of Chartered Accountants in England and Wales), Generative AI Guide, ethics page: "Generative AI tools do not make up for a lack of professional knowledge and skill; they are not fully qualified accountants." https://www.icaew.com/technical/technology/artificial-intelligence/generative-ai-guide/ethics
- AICPA (the American Institute of CPAs), October 13, 2026, on AI in audits: "Ultimately, the auditor remains responsible for the audit and the audit opinion." https://www.aicpa-cima.com/news/article/aicpa-releases-guidance-to-help-auditors-address-the-use-of-ai-in-financial-reporting-and-auditing

## The formula checks (Excel and Google Sheets)
Put these in a Check column beside the AI's totals. Change the cell ranges to match your sheet.
- Re-add a row total: =SUM(B2:G2)
- Compare it with the AI's total in H2: =IF(SUM(B2:G2)=H2,"OK","CHECK")
- Re-add a column total: =SUM(B2:B4)
- Re-add the grand total two ways: =SUM(B2:G4) and =SUM(H2:H4), which must match
- Spot a difference: =H2-SUM(B2:G2) should be 0
- Count lines the AI may have dropped: =COUNTA(A2:A4) should equal the number of shops in your data

## Before a number leaves your desk
- [ ] Every AI total has a SUM check beside it, and every check says OK.
- [ ] I can say in one sentence how the forecast was made.
- [ ] I worked on a copy of the file.
- [ ] Real figures went only into a tool my employer has approved.
- [ ] A qualified accountant reviewed it. This is not financial or tax advice.
