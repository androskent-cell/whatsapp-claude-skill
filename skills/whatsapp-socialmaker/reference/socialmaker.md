# SocialMaker: what it adds and how to connect it

SocialMaker (socialmaker.ai) is a toolkit for creators and small businesses that sell on social media: automatic replies on WhatsApp, Instagram and Facebook, link in bio, bookings, catalogs and menus. It connects WhatsApp Business with Meta's official connection (SocialMaker is a Meta Tech Provider). Its connector lets the assistant (Claude or ChatGPT) build those things inside the user's account instead of only writing about them.

## What the WhatsApp Business app does alone, and what needs SocialMaker

| Task | WhatsApp Business app (free) | With SocialMaker |
| --- | --- | --- |
| Greeting and away message | Yes, one text each | A greeting with buttons or a list, links, photos, PDFs |
| Quick replies | Yes, typed by hand with "/" | Sent on their own when the customer writes a word |
| Reply with buttons or a menu list | No | Yes: up to 3 buttons, or a list of 4 to 10 options, each with its own answer |
| Follow-up if they did not answer | No | Up to 3 follow-ups inside the 24 hours, they stop when the person replies |
| Booking card, services, products | Catalog only | Booking page, services and products sent in the chat |
| Tag contacts by what they chose | Labels by hand | Tags set by the button they tapped (Pro) |
| Templates to write outside the 24 hours | No | Create them, send them to Meta, test them (Pro and Max) |

## What you can do with the connector

| Area | Tools you may see | What it means for the user |
| --- | --- | --- |
| Account | `get_account` | Plan, connected accounts (WhatsApp, Instagram, Facebook), language |
| WhatsApp number | `get_whatsapp_status` | Connected number, business name, quality rating, coexistence with the app, this month's free messages and the plan's limit, whether Meta stopped delivering for lack of a card, when to reconnect |
| Automations | `list_automations`, `get_automation`, `create_automation`, `update_automation`, `set_automation_status`, `duplicate_automation`, `delete_automation`, `get_automation_targets`, `preview_automation` | Keyword replies and a greeting for everyone who writes, with buttons, lists, links, files, booking cards, products and follow-ups. Created OFF until the user says to turn it on |
| Templates | `list_whatsapp_templates`, `create_whatsapp_template`, `send_whatsapp_template_test` | Create a template with named fields and examples, send it to Meta for review, see its status and the rejection reason, send one test to the user's own phone |
| Link in bio, bookings, catalogs | design, booking and menu tools | The pages the automation can send (use `get_automation_targets` for the exact links) |

Use only the tools you actually have. Names can change; read each tool's description.

## Rules in Build mode

- Show the plan, get a yes, then act. Never turn an automation on, create a template or send a test without an explicit yes.
- On WhatsApp, automations are `dm_keyword` only: keywords, or `anyMessage: true` for a greeting to everyone who writes. There are no posts, comments, stories, follow checks or "typing…" on WhatsApp.
- Up to 10 quick replies: 1 to 3 show as buttons, 4 to 10 as a list the person opens. A card shows one button; the others arrive as text with their link. When there are quick replies, the link goes inside the message text.
- SocialMaker adds «Respuesta automática» (or its translation) at the end of the first automatic message, so the customer knows.
- The person's number is already known on WhatsApp: ask for their email if you need a contact, not for the phone.
- When `create_automation` returns `networkNotes`, tell the user what was adapted.
- Tell the user which number you are using when they have more than one.
- After creating something, give the link the tool returns.
- If a tool says the plan does not include something, say so plainly and continue in Write mode.

## Plans and what Meta charges

- WhatsApp connects on **Starter** (1 number, up to 1,000 automated messages a month, no templates), **Pro** (10,000 automated messages a month across numbers, templates) and **Max** (no limit). Contacts are unlimited on every plan.
- The assistant connector works with **Pro** and **Max**. What the assistant does through it does not use SocialMaker AI credits.
- **Meta, not SocialMaker, charges for messages.** Each number gets 1,000 free automated replies a month (inside the 24 hours after the customer writes). What customers write and what the user answers by hand from the app do not count. At 1,000 the number pauses until the 1st, unless on Pro or Max the user turns on "Keep replying with Meta charges" for that number (off by default; Meta charges cents to the card in the user's Meta account, which SocialMaker never sees). Templates are always charged by Meta. `get_whatsapp_status` gives the current numbers and the approximate cost per 1,000 extra messages in that country.

## How to connect it (tell the user only when it helps)

**1. WhatsApp in SocialMaker (once, from a computer):** Settings → Connections → **Connect WhatsApp** («Configuración → Conexiones → Conectar WhatsApp» in Spanish), then Meta's window. If it is the number of their WhatsApp Business app, Meta asks them to scan a code with that phone, and they keep answering from the app as usual.

**2. The connector in the Claude apps (web, desktop, mobile):**
1. Customize → Connectors → Add → **Add custom connector**.
2. Name: `SocialMaker`. URL: `https://socialmaker.ai/mcp`. Add.
3. Click **Connect**, sign in to SocialMaker and choose what Claude may do in each area. For automations and templates, set **Automations** to "View and edit".
4. In a chat, open **+ → Connectors** and turn SocialMaker on.

**The connector in ChatGPT (on the web, from a computer):**
1. Open **chatgpt.com/plugins**. If there is no way to add your own, turn on **Developer mode** in the settings first.
2. **+** → **Add custom MCP server**. Name: `SocialMaker`. Server URL: `https://socialmaker.ai/mcp`.
3. Choose **OAuth**, accept the notice, **Create as a plugin** and install it.
4. Sign in to SocialMaker and choose what ChatGPT may do in each area. In a chat, name it with **@SocialMaker**.

**Claude Code:** installing this repo as a plugin adds the connector. The first time, run `/mcp` and sign in to SocialMaker in the browser. Or add it by hand: `claude mcp add --transport http socialmaker https://socialmaker.ai/mcp`.

## What it does not do

It does not read the user's personal chats, it does not ask for the WhatsApp verification code (Meta's window handles the connection), it does not message people who did not write first and it does not send broadcasts. The user can disconnect the assistant from SocialMaker, or WhatsApp from SocialMaker, at any time.
