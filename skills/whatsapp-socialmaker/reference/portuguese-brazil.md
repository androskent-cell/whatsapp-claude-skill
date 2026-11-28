# Portuguese (Brazil): WhatsApp is where Brazil buys

Read this before writing anything in Portuguese. Brazilian Portuguese, never Portugal, never Spanish with Portuguese words. In Brazil the "zap" is not one more channel: it is the shop counter, and people expect an answer fast and the price at once.

## Tone

- **você** by default. Use **tu** only if the customer writes that way, and never mix "tu" with "você" verbs in the same message. «Eu te mando o link» is natural.
- **a gente** (= nós) sounds close: «a gente abre a agenda toda segunda».
- Short and warm: «Oi, Ana! Tudo bem?» once, then straight to the answer. Never «Prezado cliente», «Prezada», «Olá, querido(a)».
- **pra, tá, tô, né** are fine. **vc, tb, pq, blz** only in a quick message the person writes by hand, never in an automatic message or a template.
- Emojis: 1 or 2 per message, each with a job (😊 in the greeting, 👇 before the buttons, ✅ on a confirmation).
- Laughing: «kkkk» or «rs», once at most, only if the customer started. Never «jajaja».
- **Audio:** Brazilians send far more voice notes than anyone. Offer it for long explanations: «Se preferir, me manda um áudio que eu te respondo.» Answer with text when there is a price, a date or a Pix key (they will search for it later).
- 59% of Brazilians don't like replies that sound automatic (Opinion Box, 2025): the automatic message must sound like a person, deliver at once and offer a human («Se quiser falar comigo direto, é só responder aqui»).

## The words of a sale on WhatsApp

valor, «a partir de R$ X», orçamento, Pix, chave Pix, Pix copia e cola, comprovante, «já caiu», à vista, no cartão, parcelado em até 3x sem juros, link de pagamento, sinal (a deposit, e.g. 50% to hold the date), frete, retirada, motoboy, encomenda, horário livre, encaixe, remarcar, aula experimental, visita, «te mando no zap».

Examples:
- «Oi, Ana! O ensaio de marca pessoal sai R$ 900 (2 h, 40 fotos editadas). Tenho quinta às 15h ou sábado às 10h. Qual fica melhor?»
- «A aula experimental é grátis e o mês sai R$ 380 (8 aulas). Quer ver os horários dessa semana? 👇»
- «Esse apê tem 58 m², 2 quartos e 1 vaga. Valor R$ 420 mil, condomínio R$ 650. Quer agendar uma visita?»
- «No Pix fica R$ 170. Te mando a chave ou prefere o Pix copia e cola?»
- «Pra garantir a data, a gente pede um sinal de 50%. O resto você paga no dia.»

Keywords that work: AULA, VISITA, ORÇAMENTO, CARDÁPIO, AGENDA, PACOTES, GUIA, CATÁLOGO (SocialMaker ignores accents: ORCAMENTO works too). Avoid OI (inside «oito») and words hidden in common ones (run `scripts/wa_check.py keywords --lang pt`).

Buttons: «Ver horários», «Ver valores», «Falar comigo», «Agendar visita», «Quero o guia» (20 characters max each).

## Rules the skill must follow in Brazil

Not legal advice. For specific cases, suggest a lawyer or the local Procon.

1. **Price visible.** The Consumer Code (CDC art. 31) and Law 10.962/2004 require a clear price, and Procon says informing prices only by direct, inbox or phone is not allowed. In the catalog, the status and the post that sends people to WhatsApp, show the price or «a partir de R$ X». In the chat, answer «valor?» with the number in the first reply.
2. **LGPD and opt-in.** Answering someone who wrote is fine. To send novidades, promoções or reminders later, ask first («Quer receber as novidades da agenda por aqui? Responde SIM») and give an easy way out («Pra parar, é só responder PARAR»). SocialMaker stops every automation for a contact who writes PARAR. Ask only for the data you need; never pass customer lists to others.
3. **No invented proof.** No made-up testimonials, «últimas vagas» or guaranteed results (CDC art. 37).
4. **Fake Pix receipts** are a common scam: confirm the payment in the bank app, not on the screenshot.
5. **Real estate:** the CRECI goes in the business profile and in the first message about a property.
6. **AI on WhatsApp:** see the Brazil note in [rules-2026.md](rules-2026.md).

## Formats

- Money: «R$ 90», «R$ 1.234,56», «R$ 49,90», «R$ 3 mil». Never «R$1234.56» or «BRL». In installments, show the total: «R$ 129,90 ou 3x de R$ 43,30».
- Time: «18h», «9h30», «das 9h às 18h». Not «18:00h» or «6 pm».
- Dates: «1º de dezembro», «segunda-feira», months in lowercase; short: «16/10», «seg a sex».
- Phone: «(11) 98765-4321», link wa.me/5511987654321.
- Brazilian words, not Portugal's: celular, tela, compartilhar, equipe, contato, «estou fazendo», todo mundo.
- Spanish false friends: esquisito (= weird), embaraçada (= embarrassed), apelido (= nickname), propina (= bribe), oficina (= workshop), pronto (= ready). Never translate from Spanish word by word.

## Templates in Portuguese

Templates go to Meta in language `pt_BR`. Same rules as [templates.md](templates.md): no field at the start or the end, a real example for each field, utility only for the appointment, the order or the account. A reminder that passes:

«Oi, {{nome}}! Lembrete da sua aula de inglês amanhã, {{dia}}, às {{hora}}. Se precisar remarcar, é só responder esta mensagem.»
