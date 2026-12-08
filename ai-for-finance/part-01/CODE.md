# Full code: AI for Finance: Reports, Forecasts and Spreadsheets

The prompts and the checking sheet for this video, written from each maker's and the professional body's own pages (checked 2026-12-08). They were written from the docs, not run for this video.

### 1. finance-ai-prompts.md
```
# Three spreadsheet prompts for finance, with invented data (facts checked 2026-12-08)

To keep a copy: paste this into Notepad and save it as finance-ai-prompts.md with the box called Save as type set to All files. On a Mac: open TextEdit, choose Format, then Make Plain Text, before you paste and save.

The data is invented. Bramble Bakery and its shops don't exist. Use real figures only in a tool your employer has approved, and check your employer's rules first. None of this is financial or tax advice: every output is a draft a qualified accountant checks.

## The invented data (paste into a new sheet, starting at cell A1)
| Shop | Jan | Feb | Mar | Apr | May | Jun |
|---|---|---|---|---|---|---|
| Northgate | 6120 | 5980 | 6340 | 6610 | 6890 | 7020 |
| Riverside | 4210 | 4390 | 4180 | 4470 | 4650 | 4820 |
| Station Road | 3050 | 3220 | 3410 | 3380 | 3560 | 3740 |

## 1. Copilot in Excel
Where: select the Copilot icon in the lower-right corner of Excel (Microsoft's help page). It opens in edit mode by default; switch to plan mode to review its plan first. Microsoft says it might not be included with your Microsoft 365 subscription. On work accounts, Microsoft says: "Prompts, responses, and data accessed through Microsoft Graph aren't used to train foundation LLMs, including those used by Microsoft Copilot." (https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
Prompt:
Make a summary on a new sheet of the monthly sales in this table, with a total for each shop and a total for all three shops, a three-month forecast that continues the trend, and a bar chart of the six months. Use formulas, not typed numbers, so I can check them.

## 2. Gemini in Google Sheets
Where: at the top right, click Ask Gemini (computer only). Needs an eligible Google Workspace or Google AI plan; on Workspace, Business Starter doesn't include Gemini in Sheets, Business Standard does (pricing page, 2026-12-08). On Workspace, Google says: "Workspace does not use customer data for training models without customer's prior permission or instruction." (https://knowledge.workspace.google.com/admin/gemini/generative-ai-in-google-workspace-privacy-hub)
Prompt:
Create a table that summarises the monthly sales by shop, with totals, and suggest a chart that shows the six months. Tell me which cells each total uses.

## 3. ChatGPT
Where: upload a copy of the file in a chat, or use the ChatGPT for Excel and Google Sheets add-in (Excel: Home, then Add-ins; Sheets: the Extensions menu). OpenAI's advice: "For important work, duplicate the file first so you can revert if needed." On Free, Go, Plus and Pro, the pricing page says "Content is used to train our models" ("Opt-out available"); on Business, OpenAI says "We don't train our models on your organization's data by default." ChatGPT Plus was $20 a month when checked, on 2026-12-08.
Prompt:
Using this invented sales file, give me a summary table by shop and month, a simple three-month forecast with the method you used in one sentence, and a bar chart. List every total so I can re-add it with SUM.

Sources: https://support.microsoft.com/en-us/office/get-started-with-copilot-in-excel-d7110502-0334-4b4f-a175-a73abdfc118a , https://support.google.com/docs/answer/14218565 , https://workspace.google.com/pricing , https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets , https://chatgpt.com/pricing , https://openai.com/business-data/ , https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus
```

### 2. checking-ai-numbers.md
```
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
```
