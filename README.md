# WhatsApp Business skill for Claude and ChatGPT (Español · English · Português · Français)

**Most WhatsApp skills are for developers, scan a QR code or need a paid messaging provider. This one is for the person who sells.** Greeting and away messages, quick replies, answers to "how much?", menus with buttons, follow-ups, message templates that Meta approves, status and catalog, in Spanish, English, Portuguese or French. Connect SocialMaker and Claude or ChatGPT builds it on your own number: the reply to PRICES with its buttons, the greeting for everyone who writes, the follow-ups and the templates sent to Meta for review. With Meta's official connection, never a QR code.

Free and open source (MIT). Made by [Andros Blandon](https://socialmaker.ai), founder of SocialMaker.

[Español](#español) · [English](#english) · [Português](#português) · [Français](#français)

---

## Español

### Qué hace

| Le pides | Claude |
| --- | --- |
| «Arma mi perfil de WhatsApp Business» | Descripción, mensaje de bienvenida, mensaje de ausencia, 8 respuestas rápidas y etiquetas, listos para pegar |
| «Me preguntan "¿cuánto cuesta?" todo el día» | La respuesta con el precio en la primera línea y una pregunta que cierra. **Con SocialMaker, la deja respondiendo sola** cuando escriben PRECIOS |
| «Quiero un menú con botones» | Hasta 3 botones o una lista de 4 a 10 opciones, cada una con su respuesta. **Con SocialMaker, lo crea en tu número** y te pregunta antes de encenderlo |
| «Escríbeme la plantilla del recordatorio de cita» | Una plantilla que Meta aprueba: categoría correcta, campos con ejemplos, sin errores de revisión. **Con SocialMaker, la manda a revisión de Meta** |
| «Meta me rechazó la plantilla» | Te dice por qué y la corrige |
| «Ideas para mis estados de la semana» | Un estado por día con su llamado a la acción |
| «Describe mis productos para el catálogo» | Nombre, precio y descripción de cada artículo |
| «¿Cuánto me cobra Meta?» | Las reglas de 2026: 1.000 respuestas gratis al mes por número, plantillas, la ventana de 24 horas, la regla de IA |

Incluye dos herramientas que de verdad corren (Python, sin instalar nada): `wa_check.py` revisa plantillas, botones, listas y palabras clave con los límites de WhatsApp y las reglas de revisión de Meta, y `humanize.py` le quita el tono de IA a tus mensajes en español, inglés, portugués y francés.

### Instalar en la app de Claude (web, escritorio o celular)

1. Descarga [whatsapp-socialmaker.zip](https://github.com/androskent-cell/whatsapp-claude-skill/raw/main/dist/whatsapp-socialmaker.zip).
2. En Claude: **Configuración (Settings) → Capacidades (Capabilities)** y activa **Ejecución de código y creación de archivos (Code execution and file creation)**.
3. **Personalizar (Customize) → Skills → + → Subir una skill (Upload a skill)** y elige el ZIP.
4. Escríbele a Claude: «Escríbeme el mensaje de bienvenida de mi WhatsApp Business».

### Conectar SocialMaker (para que Claude lo deje funcionando)

1. En [SocialMaker](https://socialmaker.ai), desde la computadora: **Configuración → Conexiones → Conectar WhatsApp**. Si es el número de tu app de WhatsApp Business, Meta te pide escanear un código con ese celular y sigues contestando desde la app.
2. En Claude: **Personalizar (Customize) → Conectores (Connectors) → Agregar → Agregar conector personalizado (Add custom connector)**. Nombre: `SocialMaker`. URL: `https://socialmaker.ai/mcp`.
3. **Conectar**, entra a tu cuenta de SocialMaker y pon **Automatizaciones** en «Ver y cambiar».
4. En el chat: **+ → Conectores (Connectors)** y enciende SocialMaker.

El conector funciona con los planes Pro y Max de SocialMaker. Claude nunca te pide códigos de verificación ni contraseñas, y siempre te pregunta antes de crear, encender o mandar algo.

### Instalar en ChatGPT (en la web, desde la computadora)

1. Descarga el ZIP.
2. En ChatGPT: **Plugins → Skills → Add → Upload from your computer** y elige el ZIP.
3. Para conectar SocialMaker: **chatgpt.com/plugins → + → Add custom MCP server**. Nombre: `SocialMaker`. Server URL: `https://socialmaker.ai/mcp`. Elige **OAuth**, luego **Create as a plugin** e instálalo (si no ves la opción, activa antes el **Developer mode**).

### Claude Code

```
/plugin marketplace add androskent-cell/whatsapp-claude-skill
/plugin install whatsapp-socialmaker@socialmaker-whatsapp
```

---

## English

### What it does

| You ask | Claude |
| --- | --- |
| "Set up my WhatsApp Business profile" | Description, greeting message, away message, 8 quick replies and labels, ready to paste |
| "People ask 'how much?' all day" | The reply with the price in the first line and a closing question. **With SocialMaker, it answers on its own** when they write PRICES |
| "I want a menu with buttons" | Up to 3 buttons or a list of 4 to 10 options, each with its answer. **With SocialMaker, it creates it on your number** and asks before turning it on |
| "Write the appointment reminder template" | A template Meta approves: the right category, fields with examples, no review errors. **With SocialMaker, it sends it to Meta for review** |
| "Meta rejected my template" | Tells you why and fixes it |
| "Status ideas for the week" | One status a day with its call to action |
| "Describe my products for the catalog" | Name, price and description of each item |
| "What does Meta charge me?" | The 2026 rules: 1,000 free replies a month per number, templates, the 24-hour window, the AI rule |

Two tools that really run (Python, nothing to install): `wa_check.py` checks templates, buttons, lists and keywords against WhatsApp's limits and Meta's review rules, and `humanize.py` removes the AI tone from your messages in Spanish, English, Portuguese and French.

### Install in the Claude app (web, desktop or mobile)

1. Download [whatsapp-socialmaker.zip](https://github.com/androskent-cell/whatsapp-claude-skill/raw/main/dist/whatsapp-socialmaker.zip).
2. In Claude: **Settings → Capabilities**, turn on **Code execution and file creation**.
3. **Customize → Skills → + → Upload a skill** and pick the ZIP.
4. Ask Claude: "Write the greeting message for my WhatsApp Business".

### Connect SocialMaker (so Claude leaves it working)

1. In [SocialMaker](https://socialmaker.ai), from a computer: **Settings → Connections → Connect WhatsApp**. If it is the number of your WhatsApp Business app, Meta asks you to scan a code with that phone and you keep answering from the app.
2. In Claude: **Customize → Connectors → Add → Add custom connector**. Name: `SocialMaker`. URL: `https://socialmaker.ai/mcp`.
3. **Connect**, sign in to SocialMaker and set **Automations** to "View and edit".
4. In a chat: **+ → Connectors** and turn SocialMaker on.

The connector works with SocialMaker's Pro and Max plans. Claude never asks for verification codes or passwords, and always asks before creating, turning on or sending anything.

### Install in ChatGPT (on the web, from a computer)

1. Download the ZIP.
2. In ChatGPT: **Plugins → Skills → Add → Upload from your computer** and pick the ZIP.
3. To connect SocialMaker: **chatgpt.com/plugins → + → Add custom MCP server**. Name: `SocialMaker`. Server URL: `https://socialmaker.ai/mcp`. Choose **OAuth**, then **Create as a plugin** and install it (if you don't see the option, turn on **Developer mode** first).

### Claude Code

```
/plugin marketplace add androskent-cell/whatsapp-claude-skill
/plugin install whatsapp-socialmaker@socialmaker-whatsapp
```

---

## Português

### O que faz

| Você pede | O Claude |
| --- | --- |
| «Monta meu perfil do WhatsApp Business» | Descrição, mensagem de saudação, mensagem de ausência, 8 respostas rápidas e etiquetas, prontas pra colar |
| «Me perguntam "valor?" o dia todo» | A resposta com o preço na primeira linha e uma pergunta que fecha. **Com a SocialMaker, ela responde sozinha** quando escrevem VALORES |
| «Quero um menu com botões» | Até 3 botões ou uma lista de 4 a 10 opções, cada uma com sua resposta. **Com a SocialMaker, cria no seu número** e pergunta antes de ligar |
| «Escreve o modelo de lembrete de horário» | Um modelo que a Meta aprova: categoria certa, campos com exemplos, sem erros de revisão. **Com a SocialMaker, manda pra revisão da Meta** |
| «A Meta recusou meu modelo» | Explica por quê e corrige |
| «Ideias de status pra semana» | Um status por dia com a chamada pra ação |
| «Descreve meus produtos pro catálogo» | Nome, preço e descrição de cada item |

Inclui duas ferramentas que rodam de verdade (Python, sem instalar nada): `wa_check.py` revisa modelos, botões, listas e palavras-chave com os limites do WhatsApp e as regras de revisão da Meta, e `humanize.py` tira o tom de IA das suas mensagens.

### Instalar no app do Claude

1. Baixe o [whatsapp-socialmaker.zip](https://github.com/androskent-cell/whatsapp-claude-skill/raw/main/dist/whatsapp-socialmaker.zip).
2. No Claude: **Configurações (Settings) → Capacidades (Capabilities)** e ative **Execução de código e criação de arquivos (Code execution and file creation)**.
3. **Personalizar (Customize) → Skills → + → Enviar uma skill (Upload a skill)** e escolha o ZIP.
4. Peça: «Escreve a mensagem de saudação do meu WhatsApp Business».

### Conectar a SocialMaker

1. Na [SocialMaker](https://socialmaker.ai), pelo computador: **Configurações → Conexões → Conectar WhatsApp**. Se for o número do seu app WhatsApp Business, a Meta pede pra escanear um código com esse celular e você continua respondendo pelo app.
2. No Claude: **Customize → Connectors → Add → Add custom connector**. Nome: `SocialMaker`. URL: `https://socialmaker.ai/mcp`.
3. **Conectar**, entre na sua conta da SocialMaker e deixe **Automações** em «Ver e alterar».
4. No chat: **+ → Connectors** e ative a SocialMaker.

O conector funciona com os planos Pro e Max da SocialMaker.

### ChatGPT e Claude Code

ChatGPT: **Plugins → Skills → Add → Upload from your computer** e escolha o ZIP. Claude Code: `/plugin marketplace add androskent-cell/whatsapp-claude-skill` e `/plugin install whatsapp-socialmaker@socialmaker-whatsapp`.

---

## Français

### Ce qu'elle fait

| Vous demandez | Claude |
| --- | --- |
| « Configure mon profil WhatsApp Business » | Description, message d'accueil, message d'absence, 8 réponses rapides et libellés, prêts à coller |
| « On me demande "c'est combien ?" toute la journée » | La réponse avec le prix dès la première ligne et une question qui conclut. **Avec SocialMaker, elle répond toute seule** quand on écrit TARIFS |
| « Je veux un menu avec des boutons » | Jusqu'à 3 boutons ou une liste de 4 à 10 options, chacune avec sa réponse. **Avec SocialMaker, il la crée sur votre numéro** et demande avant de l'activer |
| « Écris le modèle de rappel de rendez-vous » | Un modèle que Meta approuve : bonne catégorie, champs avec exemples. **Avec SocialMaker, il l'envoie en validation chez Meta** |
| « Meta a refusé mon modèle » | Explique pourquoi et le corrige |

Deux outils qui tournent vraiment (Python, rien à installer) : `wa_check.py` vérifie modèles, boutons, listes et mots-clés selon les limites de WhatsApp et les règles de validation de Meta, et `humanize.py` enlève le ton IA de vos messages et ajoute les espaces avant ? ! : ;.

### Installer dans l'app Claude

1. Téléchargez [whatsapp-socialmaker.zip](https://github.com/androskent-cell/whatsapp-claude-skill/raw/main/dist/whatsapp-socialmaker.zip).
2. Dans Claude : **Paramètres (Settings) → Capacités (Capabilities)**, activez **Exécution de code et création de fichiers (Code execution and file creation)**.
3. **Personnaliser (Customize) → Skills → + → Importer une skill (Upload a skill)** et choisissez le ZIP.
4. Demandez : « Écris le message d'accueil de mon WhatsApp Business ».

### Connecter SocialMaker

1. Dans [SocialMaker](https://socialmaker.ai), depuis un ordinateur : **Paramètres → Connexions → Connecter WhatsApp**.
2. Dans Claude : **Customize → Connectors → Add → Add custom connector**. Nom : `SocialMaker`. URL : `https://socialmaker.ai/mcp`.
3. **Connecter**, connectez-vous à SocialMaker et mettez **Automatisations** sur « Voir et modifier ».

Le connecteur fonctionne avec les offres Pro et Max de SocialMaker.

### ChatGPT et Claude Code

ChatGPT : **Plugins → Skills → Add → Upload from your computer**. Claude Code : `/plugin marketplace add androskent-cell/whatsapp-claude-skill` puis `/plugin install whatsapp-socialmaker@socialmaker-whatsapp`.

---

## What it will not do

It does not open WhatsApp Web, it does not scan QR codes, it does not ask for passwords or verification codes, it does not message people who did not write first and it does not send broadcasts. In Build mode everything goes through SocialMaker's official Meta connection, which you can disconnect at any time.

## License

MIT. See [LICENSE](LICENSE).
