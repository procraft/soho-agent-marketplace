# SOHO Agent

[Русский](README.md) · Қазақша · [English](README.en.md)

## Codex Desktop ішінде орнату — терминалсыз

1. **Plugins → Personal → Add → Add a marketplace** ашыңыз.
2. **Add plugin marketplace** терезесінде толтырыңыз:
   - **Source:** `https://github.com/procraft/soho-agent-marketplace.git`
   - **Git ref:** `master`
   - **Sparse paths:** бос қалдырыңыз.
3. **Add marketplace** басыңыз. **SOHO Agent** marketplace таңдап, **soho-agent** плагинін орнатыңыз.
4. Ұсынылған SOHO кіруін аяқтап, жаңа чат бастаңыз.

Терминал, ZIP жүктеу немесе MCP қолмен баптау қажет емес. Бұл өрістер қазіргі Desktop интерфейсінде расталған; пакетті орнату және SOHO жүйесіне нақты кіру әлі тексерілмеген. Мектепке қосылу талаптары төменде сипатталған.

## Claude Desktop ішінде орнату — терминалсыз

### Chat және Cowork

1. Claude Desktop ішінде **Customize → Plugins** ашыңыз. Cowork үшін алдымен **Cowork** қойындысын таңдаңыз. Кейбір нұсқаларда каталог **Settings → Plugins** ішінде орналасқан.
2. **Add → Add marketplace → Add from a repository** таңдаңыз.
3. `https://github.com/procraft/soho-agent-marketplace` енгізіңіз — **`.git` қоспаңыз**. Интерфейсте **Sync** көрсетілсе, оны басыңыз.
4. **soho-agent** плагинін тауып, **Add** немесе **Install** арқылы орнатыңыз. Жаңа чат немесе Cowork тапсырмасын бастаңыз. Плагиндер Claude ақылы жоспарларында қолжетімді.

Бұл тәсіл PDF талдау skills қосады. **Chat/Cowork ішінде SOHO қосылымы пакеттің қазіргі OAuth баптауларымен әзірге қолдау көрсетілмейді:** олар жергілікті Claude Code үшін арналған. Desktop ішінде орнату мектеп деректеріне қол жеткізу құқығын өздігінен бермейді.

### Code — жергілікті сессия

SOHO жүйесіне қосылу үшін **Code** қойындысында жергілікті сессияны қолданыңыз. Claude аккаунты арқылы орнатылған плагиндер Claude Code 2.1.273 немесе жаңа нұсқасы іске қосылғанда синхрондалады; сол аккаунтқа кіріп, жаңа Code сессиясын бастаңыз.

Хабарлама өрісінің жанындағы **+ → Plugins → Add plugin** ашып, **soho-agent** таңдаңыз және әлі орнатылмаған болса, өз аккаунтыңыз үшін орнатыңыз. Marketplace көрінбесе, Code хабарлама өрісінде `/plugin marketplace add https://github.com/procraft/soho-agent-marketplace.git` орындап, каталогты қайта ашыңыз. Бұл Desktop ішіндегі пәрмен, сыртқы терминал қажет емес.

Кіру үшін Code сессиясында `/mcp` орындап, кірістірілген `plugin:soho-agent:soho` серверін таңдаңыз да, браузерде кіруді аяқтаңыз. Қазіргі пакетте осы жергілікті режимнің баптаулары бар; нақты кіру әлі тексерілмеген және мектеп үшін Agent Access қосылуы қажет. Бұл тәсіл Code бұлттық сессиясына арналмаған.

<details>
<summary>CLI арқылы орнату — терминалды қалайтындар үшін</summary>

Терминалды қаласаңыз, Codex үшін Git marketplace тіркеңіз:

```sh
codex plugin marketplace add https://github.com/procraft/soho-agent-marketplace.git
```

Содан кейін қолданбада **Plugins → SOHO Agent** арқылы **soho-agent** плагинін орнатып, жаңа сессия бастаңыз.

Плагиндерді қолдайтын **Claude Code** үшін:

```sh
claude plugin marketplace add https://github.com/procraft/soho-agent-marketplace.git
claude plugin install soho-agent@soho-agent
```

Жаңа Claude Code сессиясын бастаңыз немесе `/reload-plugins` орындаңыз. Бұл баптаулар Claude Code үшін арналған; кәдімгі Claude Desktop чатында жұмыс істеуі расталмаған.

</details>

## Ортақ GraphQL дағдысы

Codex ішінде **soho-graphql** немесе жергілікті Claude Code ішінде `/soho-agent:soho-graphql` қолданыңыз. MASTER профилі және серверде `master-graphql.v1` қолдауы болса, дағды ағымдағы Master схемасын зерттеп, қызметкердің әдеттегі құқықтарымен Query/Mutation құрастырады. Мектеп жұмыс контекстін анықтайды; рұқсат етілген желілік әмияндар, филиалдар және ортақ бизнес-операциялар сақталады. Master үшін толық оқу+жазу келісімі қажет: Query де жанама әсер беруі мүмкін. Нәтиже белгісіз болса, операция автоматты қайталанбайды; алдымен нақты күйі тексеріледі. `corpApiToken`, тасымалданатын кіру токендері және аккаунттарды ғаламдық басқару бұл API арқылы қолжетімсіз.

Ескі LEARNING профилі мен `soho_graphql_*` бөлек шағын Agent схемасын сақтайды: summary оқу және тұрақты кілті бар екі жасау операциясы. Ескі құқықтар автоматты кеңеймейді. Binary upload және PDF толық тасымалдау қосылмаған. Үйлесімді backend/consent/MCP, пакет жариялау және нақты кіру/редактор тексеруі — бөлек қадамдар; жергілікті пакет сервердің дайын екенін білдірмейді.

## Менің SOHO қосылымдарым

Codex skills тізімінен **soho-connection** таңдаңыз немесе жергілікті Claude Code ішінде `/soho-agent:soho-connection` қолданыңыз. Өз қосылымдарыңыздың бір беті көрсетіледі: ағымдағы қосылым, клиент, мектеп, қызметкер/қолдау әкімшісі, мерзімі/кері қайтарылуы және соңғы тіркелген сұрау. Қолдау режимінде тек бастамашының support қосылымдары, тікелей режимде тек қызметкердің direct қосылымдары көрсетіледі. Режимдер біріктірілмейді. Келесі бет үшін тағы көрсетуді сұраңыз. Бұл чаттар немесе онлайн күйі емес, OAuth қосылымдары; тарих минут дәлдігімен жуық көрсетіледі, дерек жоқ болса тарих белгісіз. Backend `connections.v1` енгізілуі қажет; оған дейін Master/Admin қосылымдар бетін қолданыңыз. Қарау қосылымды ажыратпайды.

## SOHO байланысын ажырату немесе қайта қосу

Codex ішінде `/`/`$` picker арқылы **soho-connection** таңдаңыз; жергілікті Claude Code ішінде `/soho-agent:soho-connection` қолданыңыз. Сценарийді көрсетіңіз: қосылымдарды қарау, ағымдағысын ажырату немесе қайта қосылу.

**Ажырату** `soho_disconnect` арқылы тек ағымдағы қосылымды кері қайтарады: сол grant қолданатын барлық чаттар қолжетімділігін жоғалтады. Басқа қосылымдар, LMS деректері және чат тарихы өзгермейді. Қате болса, нәтиже расталмаған — автоматты қайталау жоқ; [Master ішіндегі өз қосылымдарыңызды](https://master.soholms.com/profile/agent-connections) немесе Admin → `/settings/agent-connections` тексеріңіз. Ескі серверде tool болмаса, көмекші UI жолын көрсетіп, ештеңені ажыратпағанын нақты айтады.

**Қайта қосу** клиенттің қолжетімді SOHO кіру интерфейсін қолдануға көмектеседі, содан кейін `soho_context` арқылы мектепті тексереді. Ескі grant алдын ала кері қайтарылмайды, OAuth автоматты түрде ашылмайды. Қолдау мектебін ауыстыру үшін алдымен Admin Intrude ішінде таңдап, SOHO бетінде жаңа мектепті растаңыз. Кіру сәтті аяқталған соң Codex Desktop ішінде жаңа чат бастаңыз; жергілікті Claude Code ішінде native `/clear` орындауға болады. Skill чатты өзі тазаламайды; жаңа чат OAuth-ты ажыратпайды. Жоғарыдағы Chat/Cowork шектеуі сақталады. Жаңа tool үшін пакет пен remote service 0.1.1 жаңартылуы қажет; нақты сценарий әлі тексерілмеген.


## Қолдау қызметкерінің қолжетімділігі

Қолдау үшін алдымен қолданыстағы **Admin Intrude** ішінде мектеп пен қызметкерді таңдаңыз. Одан кейін Codex немесе жергілікті Claude Code ішіндегі орнатылған SOHO Agent байланысын қайта қосып, SOHO бетінде мектепті, қызметкерді және әкімшіні растаңыз. Жұмыс алдында агент `soho_context` оқып, осы деректерді көрсетеді; мектеп ауысқанда нақты таңдау қажет, жаңа чат ұсынылады.

Агент қосылымның аяқталу мерзімін бастапқы Intrude мерзімінен бөлек көрсетеді. Ескі backend қосылым мерзімін бермесе, нақты күн көрсетілмейді.

Қолжетімділік ең көбі 30 күн және бастапқы Intrude сессиясының мерзімінен аспайды. Бір немесе барлық өз байланыстарыңызды Admin → `/settings/agent-connections` немесе [Master → Агент байланыстары](https://master.soholms.com/profile/agent-connections) арқылы ажыратыңыз. Браузерден шығу MCP-ді өздігінен ажыратпайды. Бұл сценарий Chat/Cowork үшін SOHO OAuth қоспайды; орналастыру мен нақты қосылымды тексеру бөлек қадамдар болып қалады.

## Қазір не қолжетімді

Жоба әзірленіп жатыр (WIP). Орнату PDF талдауға арналған skills пен `https://api.soholms.com/mcp` MCP конфигурациясын қосады. Файл жүктеу, толық импорттау және екі Agent create операциясынан тыс LMS өзгерістері қолжетімсіз.

Орнатқаннан кейін Codex ішінде орнатылған плагиннің SOHO қосылымын ашып, кіруді таңдаңыз. Claude Code ішінде `/mcp` пәрменін орындап, `plugin:soho-agent:soho` серверін таңдап, авторизациядан өтіңіз. Браузерде SOHO ашылады: жүйеге кіріп, қажетті мектепке қол жеткізуге рұқсат беріңіз. Плагинді тексеру үшін екінші MCP серверін қолмен қоспаңыз.

Пакетте Codex пен Claude Code үшін бөлек алдын ала тіркелген OAuth client ID бар. **Нақты кіру әлі тексерілмеген:** SOHO операторы үйлесімді қызметті іске қосып, мектебіңізге Agent Access мүмкіндігін қосуы керек. Қосылым қатесі болса, токендерсіз қате мәтінін сақтап, операторға хабарласыңыз. Cursor әзірге қолдау көрсетілмейді.

GitHub пакетті алу үшін қолданылады. SOHO жүйесіне кіру және мектепке қол жеткізуге рұқсат беру — браузердегі бөлек OAuth процесі. GitHub аккаунты SOHO деректеріне қол жеткізу құқығын бермейді. Агентке құпиясөз, cookies немесе токендерді бермеңіз.

## Жаңарту

**Codex Desktop ішінде:** Plugins каталогында **SOHO Agent** marketplace жаңартып, орнатылған плагинді жаңартыңыз да, жаңа чат бастаңыз. Қайта қосқанда Source `https://github.com/procraft/soho-agent-marketplace.git`, Git ref `master` қолданыңыз, Sparse paths бос қалсын.

<details>
<summary>CLI арқылы жаңарту</summary>

```sh
codex plugin marketplace upgrade soho-agent
```

Marketplace жаңартылғаннан кейін Codex интерфейсінде орнатылған плагинді жаңартып, жаңа сессия бастаңыз.

```sh
claude plugin marketplace update soho-agent
claude plugin update soho-agent@soho-agent
```

Claude Code бағдарламасын қайта іске қосыңыз. Marketplace қайта қосу қажет болса, `https://github.com/procraft/soho-agent-marketplace.git` URL қолданыңыз.

</details>

Өзгерістер: [CHANGELOG](plugins/soho-agent/CHANGELOG.md). Пакет пен қызмет бөлек жаңартылады; фондық автоматты жаңарту іске асырылмаған.

Сүйемелдеушілерге арналған мәліметтер және клиент құжаттамасы: [English](README.en.md#maintenance).

## Conversation school connections (package 0.1.7)

The native resource is /mcp with soho.connections.manage. Use **soho-connect** (local Claude Code: /soho-agent:soho-connect) to show the current school; showing status never selects one. An explicit school ID reuses uniquely eligible existing authorization without a browser step when backend session-direct.v1 is available. Explicit conversation disconnect also applies directly. Both use the current expectedRevision; a conflict requires status refresh and a new user choice, never automatic replay. New or ambiguous authorization and older backends retain browser controls; repeat status after browser approval and verify the exact school before working.

Conversation disconnect preserves other sessions and school authorization. Legacy grant revocation is separate. Session/revision/context selectors stay only in the conversation; forks are not automatically detected. Requires backend session.v1/context-exchange.v1 and session-direct.v1 for direct actions, frontend consent controls and service 0.1.4. Installed 0.1.5, owner-mode rollout and live client acceptance remain separate steps.
