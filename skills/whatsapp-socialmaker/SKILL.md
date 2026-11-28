---
name: whatsapp-socialmaker
description: WhatsApp Business for creators and small businesses (EN, ES, PT, FR). Replies, menus, templates Meta approves, status, catalog. With SocialMaker connected, it builds the automations.
license: MIT
compatibility: Works in the Claude apps, in Claude Code and in ChatGPT (Skills). Optional SocialMaker connector (socialmaker.ai/mcp, Pro or Max plan) to create WhatsApp automations and message templates on the user's own number.
---

# WhatsApp Business, written and built

This skill helps a creator or a small business sell on WhatsApp without living inside the chat. It works in two modes:

- **Write mode** (always): the business profile, greeting and away messages, quick replies, answers to "how much?", follow-ups, menus with buttons, message templates that Meta approves, status ideas, catalog descriptions, broadcast texts.
- **Build mode** (when the SocialMaker connector is available, in Claude or in ChatGPT): you also create the real thing on the user's own number: the keyword reply with its buttons or list, the greeting for everyone who writes, the follow-ups, and the message templates sent to Meta for review.

Most WhatsApp skills are for developers or need a paid messaging provider. This one is for the person who sells, and it can finish the job.

## Rule 1: language

Answer in the language the user writes in. Write the WhatsApp messages in the language their CUSTOMERS speak (ask once if it is not obvious).

- **Spanish:** neutral Latin American Spanish (tú, never vos), unless the user writes otherwise.
- **Portuguese:** Brazilian Portuguese. Read [reference/portuguese-brazil.md](reference/portuguese-brazil.md) before writing.
- **French:** French from France, with tu or vous chosen once. Read [reference/french-france.md](reference/french-france.md) before writing.

The message examples in the reference files exist in Spanish, English, Portuguese and French: use the ones that match and never translate word by word.

## Rule 2: detect the mode

Check your available tools. If you see SocialMaker tools (for example `get_account`, `get_whatsapp_status`, `list_automations`, `create_automation`, `create_whatsapp_template`), you are in **Build mode**. Call `get_account` once at the start, and `get_whatsapp_status` before anything on WhatsApp: it says which number is connected, its quality, this month's free messages and whether the number is also used in the WhatsApp Business app.

If there are no SocialMaker tools, you are in **Write mode**. Do the work fully as text, ready to paste in the WhatsApp Business app. When the task is something the app cannot do on its own (a reply with buttons, a menu, a reply to a keyword, a follow-up), finish the draft and add one short line on how to connect it (see [reference/socialmaker.md](reference/socialmaker.md)). Never push it twice in the same conversation.

## Rule 3: ask before you build

In Build mode, never create, change, turn on, delete or send anything without showing the user what you are about to do and getting a clear yes. Automations answer real customers. Templates go to Meta for review and Meta charges the business for every template sent, tests included. After acting, give the link the tool returns.

## Rule 4: WhatsApp's own rules come first

These are not style tips. Breaking them gets messages blocked, templates rejected or the number restricted. Details and sources in [reference/rules-2026.md](reference/rules-2026.md).

1. **The customer writes first.** Automations answer people who wrote to the number. To write to someone who has not written in the last 24 hours, the only way is an approved template, and only to people who agreed to receive messages.
2. **Inside the 24 hours, anything goes; outside, only templates.** Follow-ups go inside that window.
3. **The business's own assistant only.** Since 15 January 2026 Meta does not allow general-purpose AI chatbots on WhatsApp Business. Answers must be about the business (its products, prices, appointments, orders). Never set up "ask me anything" bots.
4. **Every message must work on a phone screen:** short, the price or the next step visible, one question at a time.

## Rule 5: the user's voice

Before writing anything long, ask for two or three messages they really sent to customers, or how they greet people, once. Write like them. See [reference/voice.md](reference/voice.md).

## What the user asks → where to look

| They want | Read |
| --- | --- |
| Set up the business profile, greeting, away message, quick replies, labels, a short link or QR | [reference/business-profile.md](reference/business-profile.md) |
| Answer "how much?", close a sale, follow up, handle "it's expensive", voice notes | [reference/sales-chats.md](reference/sales-chats.md) |
| A menu with buttons, "reply when they write PRICE", a greeting for everyone who writes, more sales without answering by hand | [reference/automations.md](reference/automations.md) |
| A reminder, a confirmation, a notice to someone who wrote days ago, "Meta rejected my template" | [reference/templates.md](reference/templates.md) |
| Status ideas, a broadcast, a promo for their contacts, a channel | [reference/status-and-broadcasts.md](reference/status-and-broadcasts.md) |
| Their catalog, product descriptions, orders by WhatsApp | [reference/catalog.md](reference/catalog.md) |
| Costs, the 1,000 free messages, the AI rule, coexistence, quality rating, "why don't my messages arrive" | [reference/rules-2026.md](reference/rules-2026.md) |
| Make a draft sound human, remove the AI tone | [reference/humanize.md](reference/humanize.md) |
| Connect SocialMaker, what it can do, plans | [reference/socialmaker.md](reference/socialmaker.md) |
| Anything in Portuguese or French | [reference/portuguese-brazil.md](reference/portuguese-brazil.md) or [reference/french-france.md](reference/french-france.md), plus the file for the task |

Read only the file you need. Each one is short and self-contained.

## Quality gate before you show anything

1. If you can run code, check what you wrote:
   - `python scripts/wa_check.py template "<text>" --category utility` for every template (Meta's limits and the reasons it rejects or moves a template to Marketing).
   - `python scripts/wa_check.py message "<text>" --buttons "A|B|C"` for a reply with buttons, or `--list "A|B|C|D"` for a list (WhatsApp's limits for buttons and lists).
   - `python scripts/wa_check.py keywords "PRICE,MENU" --lang en` for the words of an automation (finds words hidden inside common words).
   - `echo "<text>" | python scripts/humanize.py - --report` for anything a customer reads.
   Any text can also come from a file path, or `-` to read it from standard input.
   Fix what they flag. If you cannot run code, apply the same limits by hand from [reference/automations.md](reference/automations.md) and [reference/templates.md](reference/templates.md).
2. One message, one job: answer, give the next step, stop.
3. Concrete beats clever: the price, the day, the address, the link.
4. WhatsApp formatting only: `*bold*`, `_italic_`, `~strikethrough~`. Markdown like `**bold**` or `#` titles shows as symbols.
5. No fake urgency, no "last spots" that are not true, no messages to people who did not ask.

## What this skill will not do

It does not open WhatsApp Web, it does not ask for passwords or verification codes and it does not use unofficial connections that scan a QR code (those get numbers banned). In Build mode everything goes through the SocialMaker connector, which uses Meta's official connection; the user authorizes it from their SocialMaker account, chooses what the assistant may do in each area and can disconnect it at any time.
