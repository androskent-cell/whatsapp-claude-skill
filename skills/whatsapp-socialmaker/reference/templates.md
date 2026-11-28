# Message templates: write ones Meta approves

A template is the only way to write to someone more than 24 hours after their last message: an appointment reminder, "your order is ready", a payment confirmation, a notice. Meta reviews every template before it can be used (usually minutes, up to 24 hours) and charges the business for every template it delivers.

Inside the 24 hours you do not need a template: a normal reply or an automation is enough, and cheaper.

## The three categories

| Category | For | Examples | Note |
| --- | --- | --- | --- |
| **Utility** | Something the customer already started: an appointment, an order, a payment, their account | Reminder, confirmation, "ready for pickup", receipt, change of time | Cheaper than marketing. Must not promote anything |
| **Marketing** | Promotions, offers, news, invitations, "we miss you" | Launch, discount, new class, event | Only to people who agreed to receive messages. Meta does not deliver marketing templates to US (+1) numbers. Meta also limits how many marketing messages each person receives from all businesses |
| **Authentication** | One-time codes | "Your code is 123456" | Meta's fixed text; you do not write it |

Meta checks the category against the text. If a template marked Utility reads like marketing (an offer, "don't miss it", a discount, even mixed into a reminder), Meta approves it as **Marketing** (and charges it as such). Keep utility templates boring: the what, the when, how to change it. Vague texts (only "{{1}}", only "Congratulations!") are treated as marketing.

## Meta's rules (they reject or recategorize templates that break them)

- **Body:** up to 1,024 characters. **Header** (text): up to 60, one field at most. **Footer:** up to 60, no fields. **Button text:** up to 25. Up to 10 buttons in total (quick replies, up to 2 website links, 1 phone, 1 copy code).
- **Fields:** `{{1}}`, `{{2}}`… in order from 1, or named fields in lowercase letters, numbers and underscores, no accents (`{{first_name}}`, `{{dia}}`). With SocialMaker you can write any name (`{{Customer name}}`, `{{Día}}`) and it converts them for Meta.
- **Never start or end the text with a field.** «{{1}}, tu cita es mañana» is rejected; «Hola {{1}}, tu cita es mañana a las {{2}}. Responde para cambiarla.» passes.
- **Not too many fields for the length.** Meta rejects templates that are mostly fields. Keep at least a full sentence of fixed text around them.
- **No #, $ or % inside a field name,** and every brace closed.
- **A real example for every field** («Andrea», «martes 2 de diciembre», «7:00 p. m.»). Placeholder examples like "test" or "xxx" get rejected.
- **Name:** lowercase letters, numbers and underscores (`class_reminder`), up to 512 characters.
- **Never** ask for full card, bank or ID numbers; never threaten (legal action, public shaming); do not copy the body and footer of another of your templates.
- Full links of your own site; link shorteners (bit.ly…) look like spam.
- Emojis: few in the body, none in buttons.

Run `scripts/wa_check.py template "<text>" --category utility` before sending one.

## Templates that pass (fill the fields)

**Appointment or class reminder (Utility)**
- ES: «Hola {{nombre}}, te recuerdo tu {{servicio}} mañana {{dia}} a las {{hora}}. ¿Me confirmas respondiendo este mensaje?»
- EN: "Hi {{name}}, a reminder of your {{service}} tomorrow, {{day}} at {{time}}. Can you confirm by replying to this message?"
- PT: «Oi, {{nome}}! Lembrete do seu {{servico}} amanhã, {{dia}}, às {{hora}}. Pode confirmar respondendo esta mensagem?»
- FR: «Bonjour {{prenom}}, nous vous rappelons votre {{prestation}} demain, {{jour}} à {{heure}}. Pouvez-vous confirmer en répondant à ce message ?»

**Order or work ready (Utility)**
- ES: «Hola {{nombre}}, tu {{pedido}} ya está listo. Puedes pasar por él hoy de {{horario}} en {{direccion}}. Si prefieres envío, respóndenos aquí.»
- EN: "Hi {{name}}, your {{order}} is ready. You can pick it up today, {{hours}}, at {{address}}. If you'd rather have it delivered, reply here."

**Payment received (Utility)**
- ES: «Hola {{nombre}}, recibimos tu pago de {{monto}} por {{concepto}}. Gracias. Cualquier duda, responde a este mensaje.»
- PT: «Oi, {{nome}}! Recebemos seu pagamento de {{valor}} referente a {{item}}. Obrigado! Qualquer dúvida, é só responder aqui.»

**Visit or call confirmation (Utility, real estate, agencies, developers)**
- ES: «Hola {{nombre}}, quedó agendada tu {{visita}} el {{dia}} a las {{hora}} en {{lugar}}. Si necesitas cambiarla, respóndeme por aquí.»
- EN: "Hi {{name}}, your {{call}} is booked for {{day}} at {{time}}. If you need to move it, just reply here."

**New dates or launch (Marketing, only to people who said yes)**
- ES: «Hola {{nombre}}, abrí las fechas de {{mes}} para {{servicio}}. Quedan pocas los fines de semana: si quieres una, respóndeme QUIERO. Escribe STOP si no quieres recibir estos mensajes.»
- EN: "Hi {{name}}, {{month}} dates for {{service}} are open. Weekends go first: reply YES if you want one. Reply STOP to stop these messages."

## What gets a template rejected or moved to Marketing

| Problem | Fix |
| --- | --- |
| Starts or ends with a field | Add words before the first field and after the last |
| Too many fields for the text | Fewer fields, more fixed text |
| "Utility" with an offer inside | Take the offer out, or send it as Marketing |
| A field with no example, or a fake example | Give a realistic example for each field |
| Asks for card, bank or ID numbers | Ask for the last 4 digits at most, or send a payment link |
| Same body and footer as another template | Change the wording |

If Meta rejects it, read the reason (in SocialMaker: `list_whatsapp_templates` shows it), fix that one thing and send it again. A decision takes up to 24 hours; an appeal, another 24.

## Build mode

1. `get_whatsapp_status`: the number and its quality.
2. `list_whatsapp_templates`: do not duplicate an existing one; reuse it if it already exists in that language.
3. Show the user the text, the category, the fields with their examples and the language (`es`, `en`, `en_US`, `pt_BR`, `fr`). On yes, `create_whatsapp_template`.
4. Check it later with `list_whatsapp_templates` (PENDING → APPROVED or REJECTED with the reason).
5. Test only with a yes and only to the user's own phone: `send_whatsapp_template_test`. Meta charges the test too.

Templates need SocialMaker Pro or Max. SocialMaker never sends templates in bulk: it creates and tests them; the user decides who receives them.
