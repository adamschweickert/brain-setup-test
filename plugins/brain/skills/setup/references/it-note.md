Hi,

I'm setting up Claude (the AI assistant from Anthropic) to work with my Microsoft 365 account. Could you approve it before my setup call? Claude can only see what I can already see.

1. Only if we have a company Claude plan (Team or Enterprise): a Claude owner opens Organization settings, then Connectors, clicks Add, and adds Microsoft 365.

2. A Microsoft 365 Global Administrator opens https://claude.ai/customize/connectors, finds Microsoft 365, clicks Connect, signs in with a work account, and checks the box to approve it for the whole organization. If you don't have a Claude account, the guide below shows another way.

3. So Claude can draft emails for me on a company Claude plan: approve the write permissions, then set the write tools to "Always ask" in Organization settings, Connectors. Claude will check with me before it uses them.

4. Only if we transcribe our Teams meetings: in the Teams admin center, open Meetings, then Meeting settings, find Transcript API access, and turn on Microsoft Graph access. It's off by default.

Claude's setup guide for admins: https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector

Thank you!
