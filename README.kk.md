# SOHO Agent

[Русский](README.md) · Қазақша · [English](README.en.md)

## Агент көмегімен орнату және қосу

Сұрауды толық көшіріп, Codex немесе Claude чатына қойыңыз. Агент клиент баптауларын басқара алса, қолжетімді қадамдарды өзі орындайды. Қалған қадамдарды экраныңызға қарап түсіндіреді.

```text
SOHO Agent (soho-agent) плагинін орнатып, осы чатты SOHO жүйесіне қосуға
көмектес. Қосылу режимі белгісіз болса, мектеп кабинетінен бе, әлде
Admin бөлімінен бе келгенімді сұра. Admin бөлімінде қолдау режимі қажет.

Қай клиент пен режимді қолданып отырғанымды және қандай құралдар
қолжетімді екенін анықта. Келесі қадамға қажет болса, нұсқасын сұра
немесе жеке деректерсіз скриншот жіберуімді өтін. Экрандағы интерфейске
немесе OpenAI не Anthropic компаниясының өзекті ресми нұсқаулығына
сүйен. Хабарламамның тілінде жауап бер, ал батырмалардың атауын менің
экранымда қалай жазылса, солай көрсет.

soho-agent орнатылғанын тексер. Ресми каталогты пайдалан:
https://github.com/procraft/soho-agent-marketplace. Codex Git URL сұраса,
https://github.com/procraft/soho-agent-marketplace.git мекенжайын енгіз.
Git ref және Sparse paths өрістері көрінсе, Git ref өрісіне master жаз,
ал Sparse paths өрісін бос қалдыр. Claude жүйесінде мектепті қосу үшін
жергілікті Claude Code сессиясын пайдалан. Бұл пакет Claude Chat пен
Cowork режимдерінде PDF талдай алады. Мектепке кіру жергілікті Code
режимінде қолжетімді.

Клиенттің кіріктірілген құралдарымен қолжетімді қадамдарды орында.
Әрекетті тек мен орындай алсам, келесі бір қадамды және енгізетін нақты
мәнді бер. Қажетті мектепті soho-connect арқылы таңда. Admin арқылы
қосылып жатсам және жаңа рұқсат қажет болса, қосылу сілтемесін беріп,
Admin ішінде мектеп иесін немесе қызметкерін таңдауымды сұра. SOHO
бетінде жүйеге өзім кіріп, рұқсатты өзім растаймын. Чатта құпия
деректерді сұрама.

Жүйеге кірген соң, soho-connect арқылы күйді тексер. Орнатылғаны және
қажетті мектепке қосылғаны расталды ма, соны айт. Қолдау режимінде
қызметкер мен қолдау әкімшісін де тексер. Қате болса, келесі қадамды
ұсын. Мектеп деректерін өзгертпе.
```

## Ортақ GraphQL дағдысы

Codex ішінде **soho-graphql** немесе жергілікті Claude Code ішінде `/soho-agent:soho-graphql` қолданыңыз. MASTER профилі және серверде `master-graphql.v1` қолдауы болса, дағды ағымдағы Master схемасын зерттеп, қызметкердің әдеттегі құқықтарымен Query/Mutation құрастырады. Мектеп жұмыс контекстін анықтайды; рұқсат етілген желілік әмияндар, филиалдар және ортақ бизнес-операциялар сақталады. Master үшін толық оқу+жазу келісімі қажет: Query де жанама әсер беруі мүмкін. Нәтиже белгісіз болса, операция автоматты қайталанбайды; алдымен нақты күйі тексеріледі. `corpApiToken`, тасымалданатын кіру токендері және аккаунттарды ғаламдық басқару бұл API арқылы қолжетімсіз.

Ескі LEARNING профилі мен `soho_graphql_*` бөлек шағын Agent схемасын сақтайды: summary оқу және тұрақты кілті бар екі жасау операциясы. Ескі құқықтар автоматты кеңеймейді. Binary upload және PDF толық тасымалдау қосылмаған. Үйлесімді backend/consent/MCP, пакет жариялау және нақты кіру/редактор тексеруі — бөлек қадамдар; жергілікті пакет сервердің дайын екенін білдірмейді.

## Менің SOHO қосылымдарым

Codex skills тізімінен **soho-connection** таңдаңыз немесе жергілікті Claude Code ішінде `/soho-agent:soho-connection` қолданыңыз. Өз қосылымдарыңыздың бір беті көрсетіледі: ағымдағы қосылым, клиент, мектеп, қызметкер/қолдау әкімшісі, мерзімі/кері қайтарылуы және соңғы тіркелген сұрау. Қолдау режимінде тек бастамашының support қосылымдары, тікелей режимде тек қызметкердің direct қосылымдары көрсетіледі. Режимдер біріктірілмейді. Келесі бет үшін тағы көрсетуді сұраңыз. Бұл чаттар немесе онлайн күйі емес, OAuth қосылымдары; тарих минут дәлдігімен жуық көрсетіледі, дерек жоқ болса тарих белгісіз. Backend `connections.v1` енгізілуі қажет; оған дейін Master/Admin қосылымдар бетін қолданыңыз. Қарау қосылымды ажыратпайды.

## SOHO байланысын ажырату немесе қайта қосу

Codex ішінде `/`/`$` picker арқылы **soho-connection** таңдаңыз; жергілікті Claude Code ішінде `/soho-agent:soho-connection` қолданыңыз. Сценарийді көрсетіңіз: қосылымдарды қарау, ағымдағысын ажырату немесе қайта қосылу.

**Ажырату** `soho_disconnect` арқылы тек ағымдағы қосылымды кері қайтарады: сол grant қолданатын барлық чаттар қолжетімділігін жоғалтады. Басқа қосылымдар, LMS деректері және чат тарихы өзгермейді. Қате болса, нәтиже расталмаған — автоматты қайталау жоқ; [Master ішіндегі өз қосылымдарыңызды](https://master.soholms.com/profile/agent-connections) немесе Admin → `/settings/agent-connections` тексеріңіз. Ескі серверде tool болмаса, көмекші UI жолын көрсетіп, ештеңені ажыратпағанын нақты айтады.

**Қайта қосу** клиенттің қолжетімді SOHO кіру интерфейсін қолдануға көмектеседі, содан кейін `soho_context` арқылы мектепті тексереді. Ескі grant алдын ала кері қайтарылмайды, OAuth автоматты түрде ашылмайды. Кіру сәтті аяқталған соң Codex Desktop ішінде жаңа чат бастаңыз; жергілікті Claude Code ішінде native `/clear` орындауға болады. Skill чатты өзі тазаламайды; жаңа чат OAuth-ты ажыратпайды. Жоғарыдағы Chat/Cowork шектеуі сақталады. Жаңа tool үшін пакет пен remote service 0.1.1 жаңартылуы қажет; нақты сценарий әлі тексерілмеген.


## Қолдау қызметкерінің қолжетімділігі

Платформа қызметкерінің өз есептік жазбасымен кіріңіз. Растамас бұрын сандық ID мен «Қолдау» режимін тексеріңіз. Кіру алдында Intrude іске қосудың қажеті жоқ.

Егер **soho-connect** қайта кіру қажет екенін хабарласа, әдеттегі құқықтарыңыз сақталады. Codex ішінде плагиннің SOHO қосылымын ашып, кіруді таңдаңыз. Жергілікті Claude Code ішінде `/mcp` → `plugin:soho-agent:soho` → Authenticate таңдаңыз. Сол ID арқылы қайта кіріп, растау алдында «Қолдау» режимін тексеріңіз. Жаңа сессияда **soho-connect** шақырып, мектеп пен қызметкерді таңдау үшін жаңа сілтеме алыңыз. Ескі сілтеме қолдау режимін қоспайды.

Агент қосылымның аяқталу мерзімін бастапқы Intrude мерзімінен бөлек көрсетеді. Ескі backend қосылым мерзімін бермесе, нақты күн көрсетілмейді.

Intrude арқылы мектепке қолжетімділік ең көбі 30 күн және бастапқы Intrude сессиясының мерзімінен аспайды. Бір немесе барлық өз байланыстарыңызды Admin → `/settings/agent-connections` немесе [Master → Агент байланыстары](https://master.soholms.com/profile/agent-connections) арқылы ажыратыңыз. Браузерден шығу MCP-ді өздігінен ажыратпайды. Бұл сценарий Chat/Cowork үшін SOHO OAuth қоспайды; орналастыру мен нақты қосылымды тексеру бөлек қадамдар болып қалады.

## Қазір не қолжетімді

Жоба әзірленіп жатыр (WIP). Орнату PDF талдауға арналған skills пен `https://api.soholms.com/mcp` MCP конфигурациясын қосады. Файл жүктеу, толық импорттау және екі Agent create операциясынан тыс LMS өзгерістері қолжетімсіз.

Орнатқаннан кейін Codex ішінде орнатылған плагиннің SOHO қосылымын ашып, кіруді таңдаңыз. Claude Code ішінде `/mcp` пәрменін орындап, `plugin:soho-agent:soho` серверін таңдап, авторизациядан өтіңіз. Браузерде ID мен режимді тексеріп, плагинге кіруді растаңыз, содан кейін **soho-connect** арқылы мектепті таңдаңыз. Плагинді тексеру үшін екінші MCP серверін қолмен қоспаңыз.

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

## Әр чатта мектепке бөлек қосылу

Пакеттің 0.1.12 және сервистің 0.1.8 нұсқасынан бастап **soho-connect** мектепті таңдамай тұрып плагинге кірген пайдаланушының аты-жөнін, сандық ID мәнін және режимін («Қолдау» немесе «Қарапайым пайдаланушы») көрсетеді. Ескі серверде тек расталған ID қолжетімді. Оны сілтемені ашқан пайдаланушының ID мәнімен салыстырыңыз.

The native resource is /mcp with soho.connections.manage. Use **soho-connect** (local Claude Code: /soho-agent:soho-connect) to show the current school; showing status never selects one. An explicit school ID reuses uniquely eligible existing authorization without a browser step when backend session-direct.v1 is available. Explicit conversation disconnect also applies directly. Both use the current expectedRevision; a conflict requires status refresh and a new user choice, never automatic replay. New or ambiguous authorization and older backends retain browser controls. With package 0.1.14, service 0.1.10 and session-wait.v1, the assistant shows the link and waits up to 40 seconds, subject to the client timeout. After a slow approval or interrupted wait, it checks the same session on your next message. Keep using the original link while valid. No special reply is needed.

Conversation disconnect preserves other sessions and school authorization. Legacy grant revocation is separate. Session/revision/context selectors stay only in the conversation; forks are not automatically detected. Requires backend session.v1/context-exchange.v1 and session-direct.v1 for direct actions, frontend consent controls and service 0.1.4. Installed 0.1.5, owner-mode rollout and live client acceptance remain separate steps.
