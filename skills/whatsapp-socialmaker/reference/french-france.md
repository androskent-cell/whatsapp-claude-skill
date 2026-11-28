# French (France): WhatsApp for a business, done the French way

Read this before writing anything in French. Written for France, with notes for Belgium, Switzerland and Quebec at the end. WhatsApp is on almost every phone in France, but writing to a business there is less common than in Latin America or Brazil, and unsolicited messages are badly received (and regulated). Use WhatsApp to answer, confirm and take orders, never to push promotions without consent.

## Tu or vous

- **vous** by default in every business message, automatic replies and templates included.
- Switch to **tu** only if the customer writes tu first, or for a young niche where the brand already says tu everywhere (a creator, a barber). Then keep it in every message.
- Save it in the voice note: `Registre: tu | vous` (see [voice.md](voice.md)).

## Tone

- Sober and concrete: the price, the time slot, the address. Salesman enthusiasm sounds like a scam.
- «Bonjour» to open, then the answer. One exclamation mark at most per message.
- Never «Cher client», «N'hésitez pas à me contacter» (write «Écrivez-moi»), «Offre exceptionnelle», «Dernière chance !!!».
- Emojis: none or one, with a job.

Examples:
- «Bonjour ! Le cours d'essai est offert et le mois coûte 140 € TTC (8 cours de 50 min). Je vous montre les créneaux de la semaine ?»
- «Bonjour Léa, la visite du T3 rue Garibaldi est possible jeudi à 18 h 30 ou samedi à 10 h. Laquelle vous convient ?»
- «Votre commande est prête : 2 plateaux apéro, 64 € TTC. Retrait à partir de 17 h, 12 rue des Capucins.»

Keywords: short, no accent: TARIF, RDV, VISITE, DEVIS, MENU, GUIDE, COURS. Buttons: «Voir les créneaux», «Voir les tarifs», «Parler avec moi» (20 characters max each).

## Rules the skill must follow in France

Not legal advice. Before publishing legal text, check it on Legifrance or with the CNIL.

1. **Price visible, TTC.** Every seller must show the price before the sale, on every channel, in euros including tax. Answer «combien ?» with the number in the first reply; for custom work, «sur devis» with what changes the price and whether the quote is free. A discount shows the reference price (the price of the previous 30 days).
2. **Consent for promotions (RGPD, prospection électronique).** Writing to a consumer to sell needs their prior consent. Answering someone who wrote is fine. To send offers later, ask («Vous souhaitez recevoir nos offres par WhatsApp ? Répondez OUI»), say why, and give the way out in every promotional message: «Répondez STOP pour ne plus recevoir de messages». SocialMaker stops every automation for a contact who writes STOP.
3. **AI disclosure (EU AI Act, art. 50, from 2 August 2026).** If an AI writes the replies, say so in the first message («Vous échangez avec un assistant automatique, une personne peut prendre le relais») and offer a person. SocialMaker already adds «Réponse automatique» to the first automatic message.
4. **No sensitive data** (health, documents) by WhatsApp message.
5. **Real estate:** the professional card number (carte T) and the agency go in the business profile.

## Typography

- A space before ? ! ; (narrow no-break space) and before : (no-break space). `scripts/humanize.py` adds them to French text.
- Money: «45 €», «1 234,56 €», «45 € TTC». Never «€45» or «45.00€».
- Time: «18 h 30» or «18h30». Never «6:30 PM». Dates: «lundi 3 novembre» (lowercase), 1er, 2e.
- Phone: «06 12 34 56 78», link wa.me/33612345678 (no 0 after 33).

## Templates in French

Templates go to Meta in language `fr`. A reminder that passes:

«Bonjour {{prenom}}, nous vous rappelons votre rendez-vous du {{date}} à {{heure}}. Pour le modifier, répondez simplement à ce message.»

## Belgium, Switzerland, Quebec

- **Belgium:** like France; «GSM», «septante», «nonante».
- **Switzerland:** vous by default; «CHF 1'234.50»; «natel».
- **Quebec:** tu is common from the first contact; no space before ? ! ; (the space before : stays); «1 234,56 $»; «cellulaire», «texto».
