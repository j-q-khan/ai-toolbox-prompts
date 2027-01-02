# Sources: AI Agent Business Mistakes: 8 to Avoid, and the Early Sign of Each

Part 10 of the AI Agent Business series. Checked January 1, 2027.

- AI Incident Database, incident 639: https://incidentdatabase.ai/cite/639 "A Canadian small claims tribunal reportedly ordered Air Canada to pay $812.02 in damages and court fees after its website chatbot allegedly provided inaccurate information about bereavement fare eligibility"; its menu has Discover
- The Register, one of the reports listed under incident 639: https://www.theregister.com/2024/02/15/air_canada_chatbot_fine/ "a total of CA$812.02, including CA$650.88 in damages", so the dollars are Canadian
- AI Incident Database, search page: https://incidentdatabase.ai/apps/discover/ opens without an account; an account is for notices of new incidents
- Psychology Today, how to run a premortem: https://www.psychologytoday.com/us/blog/seeing-what-others-dont/201510/the-pro-mortem-method imagine a time such as six months ahead when the plan "has been a disaster", then "the next two minutes to write down all the reasons", then collect them; the page is about the opposite exercise, and the premortem is one paragraph in it
- Harvard Business Review, the method's 2007 article (summary only): https://hbr.org/2007/09/performing-a-project-premortem the team assumes the project "has just failed"
- Fider, project page: https://github.com/getfider/fider AGPLv3 license; newest release v0.43.0, December 28, 2026; "a feedback portal for feature requests and suggestions"
- Fider, security notices: https://github.com/getfider/fider/security/advisories 20 published; the newest are dated December 28, 2026, the day 0.43.0 came out
- Fider, hosted: https://fider.io and https://fider.io/pricing "Fider is free! The only limit is a fair use policy of 250 feedback items"; "No credit card required"; a Pro plan at $25 a month; it calls a board "a public list of ideas"
- Fider, privacy settings in its code: https://github.com/getfider/fider/blob/main/public/pages/Administration/pages/PrivacySettings.page.tsx "A private board prevents unauthenticated users from viewing or interacting with its content"; the switch is labelled "Private Board" and has no paid-plan check there; private boards always have sign-ups disabled, so new people need an invitation
- Fider, new boards start public: https://github.com/getfider/fider/blob/main/app/services/sqlstore/postgres/tenant.go the code creates each board with is_private set to false
- Fider, running your own: https://docs.fider.io/hosting-instance needs Docker and PostgreSQL 12+, and "cannot start without an email provider"; its file uses the "stable" image, "the latest published release"; its steps are written for a Linux folder, /var/fider
- Fider, signing up, menu, welcome message and invitations, in its code: https://github.com/getfider/fider/blob/main/public/pages/SignUp/SignUp.page.tsx and https://github.com/getfider/fider/blob/main/public/components/UserMenu.tsx ("Site Settings") and https://github.com/getfider/fider/blob/main/public/pages/Administration/pages/GeneralSettings.page.tsx and https://github.com/getfider/fider/blob/main/public/pages/Administration/pages/Invitations.page.tsx "a maximum of 30 recipients each time"; "only pro tenants may customize the invite copy"
- Fider 0.43.0 release notes: https://github.com/getfider/fider/releases/tag/v0.43.0 four security notices fixed; it refuses to start with an example `JWT_SECRET`
- U.S. Embassy Canberra, after-hours answering, 2024: https://www.usaspending.gov/award/CONT_AWD_19AS2024P0804_1900_-NONE-_-NONE- signed June 17, 2024, 3 offers
- U.S. Embassy Canberra, after-hours answering, 2026: https://www.usaspending.gov/award/CONT_AWD_19AS2026C0006_1900_-NONE-_-NONE- signed August 18, 2026, 9 offers, "mission wide", so it may be a bigger job
- OpenAI, models being switched off: https://developers.openai.com/api/docs/deprecations lists each model, its shutdown date and a replacement
- Anthropic, models being retired: https://platform.claude.com/docs/en/about-claude/model-deprecations "at least 60 days' notice before retirement" for publicly released models
