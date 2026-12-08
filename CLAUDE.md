# Solby — база проекта

> Для Claude: сначала «Сейчас» и всё до «Закладок», журнал — по задаче. После каждой правки, попытки фикса и проверки добавь строку в «Журнал» и разнеси важное по разделам. Метки: !! критично, ! важно.

## Сейчас · обновлено 2026-12-08
- Этап: ! 0.1.2 — новая вкладка по схеме Андрия, меню и окна крупнее, кнопка аккаунта Google, фикс «после видео на весь экран пропала навигация». Ждём проверку на Windows.
- Что: настоящий браузер для Windows из концепта Koit v4 («небо, которому можно верить»), младший брат Lobby. Для геймеров и обычных людей.
- Стек и где лежит: Electron 45 (Chromium), Node 22; @ghostery/adblocker-electron, tldts, koffi; electron-builder → NSIS. Репозиторий — у Андрия на GitHub (имя уточнить), архив solby-0.1.0.zip. Концепт — Design-канвас Koit (артефакт 1796733293-324f, база в его CLAUDE.md).
- Готово: рамка-небо по солнцу (4 фазы + ручной выбор, 8 городов), вкладки (закрепление, гаснут через 150 мин, отдых в 04:00 → «Вчера»), Today (дуга солнца, луна ночью, точки вкладок дня, «Вчера»), Quiet (реклама/трекеры, поддержать сайт), Guard (подделки адресов), опасные загрузки (держатся до «Оставить»), громкость 0–300 % + «Чётче голос», режим матча (авто на Windows), разрешения сайтов, поиск на странице, масштаб, PDF, ошибки по-человечески, «браузер по умолчанию» (Windows), значок.
- В работе / следующий шаг: 1) собрать на GitHub Actions; 2) проверить на Windows то, что здесь не проверить (см. «не проверено»); 3) по отзыву — правки.
- Известные баги: вход в Google и выход из полноэкранного видео проверены только здесь (Linux), на Windows — нет. Риски на Windows: прозрачность overlay-вью, рамка без системной (frame:false) на 125/150 % масштабе.
- Последняя проверка: 2026-12-08 — Linux Xvfb 1440×900: 19 экранов ✓ (npm run smoke), npm run check 312 ✓, вход в Google на подмене (SOLBY_SIGNIN_TEST) ✓, смоук 24 шага ✓, упакованный linux-dir из asar ✓. Не проверено: Windows (установщик, авто-матч koffi, MOTW, регистрация браузера, звук/буст), высокий DPI, тёмная тема Windows.

## Решения и правила (утверждено — без согласия не менять)
- !! Название Solby (созвучно Lobby), выбрал Андрий 2026-12-08. «Настоящий браузер» на Electron, не концепт.
- !! Lobby закреплён первой вкладкой при первом запуске (app.lobby-voice.online). Значок Lobby — только настоящий (жук f-lobby), не рисовать свой.
- !! Всё, что говорит браузер, «свисает с неба»: один слой за раз (computeLayer: pop > perm > guard > dlask > summary > matchbar > toast), прозрачный overlay WebContentsView поверх вкладки.
- !! Опасные загрузки качаются в *.solby-hold во временной папке и попадают в «Загрузки» только после «Оставить». pause() не использовать (гонка с маленькими файлами).
- !! Установщик не перехватывает ссылки и файлы: только регистрирует Solby как браузер (build/installer.nsh), выбор — в Параметрах Windows. fileAssociations в electron-builder не включать.
- ! Guard: бренды-слова (steam, apple, discord, telegram, battle, twitch, outlook, amazon, blizzard) требуют второй улики (login, gift, trade…); первая буква в опечатке должна совпадать; HOSTED-хостинги проверяют поддомен. Любое изменение — прогнать npm run check (списки FAKE/REAL).
- ! Дизайн: шрифт Onest, иконки рядом со значениями всегда, без «пилюль» и коробок, ровные отступы. UI на английском. Тени плавающих карточек укладываются в отступ M=28 overlay.
- ! Значок: пиксельное солнце 9×9 на белом круге с серым краем (семья с жуком Lobby), scripts/make-icon.py. f-solby — тот же знак в рамке и меню.
- ! Ручное небо на Today показывает тот момент дня (рассвет = солнце на восходе, ночь = луна); «Следовать за солнцем» — реальное время. Луна вместо солнца, если до восхода/после заката больше часа.
- ! Свои страницы (solby://today|blocked|error) получают solby:refresh при смене фазы/места/Quiet/«Вчера».
- !! Новая вкладка — по схеме Андрия (08.12): крупные часы как на iPhone → дата · город · восход · закат (с иконками) → линия горизонта → поиск «Search Google…» → «твои сайты» (до 10, как в Google, × убирает) → «N tabs rested last night · Show». Дуги солнца, точек вкладок и списка «How Solby keeps tabs calm» больше нет. Солнце/луна не заходят на часы.
- ! Всплывающие окна «крупнее, свободнее, понятнее» (его отзыв): 15px, строки 48/62px, ширина ×1.18 (place), разделы с подписями (.glabel), вкл/выкл — переключатель .sw, галочка — только выбор из нескольких (небо).
- ! Аккаунт Google: кнопка #acctbtn справа («Sign in» → фото/буква после входа); вход определяется по cookie SID на google.com, имя/почта/фото — ListAccounts (как у Chrome). Пароли Solby не хранит.
- !! Вход в Google (signin.js): на https://accounts.google.com имя без версии Chrome («Chrome Safari/537.36», как Ferdium); при странице отказа (/signin/…rejected) → режим Firefox (settings.googleUa='firefox', навсегда) и повтор входа. Заголовки и navigator.userAgent всегда совпадают; в режиме Firefox скрыт navigator.userAgentData и нет sec-ch-ua.
- ! Обычное имя везде: Electron-UA без Electron/solby и с урезанной версией Chrome/156.0.0.0 (signin.reduceUA).

## Не повторять (пробовали — не сработало)
- !! Брать размер листа от рамки во время полноэкранного видео: рамка закрыта, на Windows она «спит» и не присылает новый размер → после выхода вкладка оставалась на весь экран. Во время fullscreen layout-отчёты игнорируются, после выхода — relayoutShell().
- !! wc.setUserAgent() во время загрузки: Chromium перезагружает страницу (редирект Gmail → вход превращался в перезагрузку). Менять имя только перед своим loadURL, после did-stop-loading или перезапуском перехода (watchSignin).
- !! risky-загрузка через item.pause() в will-download: маленький файл успевает скачаться до паузы → файл без вопроса. Решение — hold-файл.
- !! Сборка NSIS на Linux: electron-builder запускает wine для деинсталлятора (spawn wine ENOENT). Собирать на windows-latest (Actions).
- ! Фокус на первую кнопку при открытии карточки → кольцо фокуса после клика мышью. Фокус — на саму карточку (.kpop:focus без outline).
- ! Тень карточки шире отступа overlay → видимый серый прямоугольник на белых страницах.
- ! Звёзды плиткой 230×210 → ровный ряд «пылинок» в полосе вкладок. Теперь 3 слоя с некратными размерами, тусклые.
- ! Затмение (матч) на top:-72px лезло на вкладку. Теперь только ободок сверху (top:-102px).
- ! В смоуке адресная строка — input #q, а не #omni (это обёртка).

## Пройдено (решённые проблемы)
- ! После видео на весь экран пропадала навигация (YouTube, Windows, отзыв 08.12) → старый размер листа + рамка не перемерялась → игнор layout в fullscreen, relayoutShell, Esc всегда выходит (2026-12-08; на Windows не проверено)
- ! «Браузер или приложение небезопасны» при входе в Gmail (отзыв 08.12) → Google не узнаёт встроенный Chromium → signin.js + applySignin/watchSignin/signinRefused (2026-12-08; на настоящем Google не проверено)
- ! Ctrl+T показывал адрес прошлой вкладки → focusOmni сначала отправляет состояние (flush), потом фокус (2026-12-08)
- ! Today не менял цвета при смене неба → solby:refresh из flush() (2026-12-08)
- ! Подписи «Восход/Закат» налезали → селектор .times>span (2026-12-08)
- ! «О сайте» для file:// писал «Not secure» → флаг local, иконка файла (2026-12-08)
- ! Ложные тревоги Guard: twitchy/switch/pcloud/cloud/bottle/telegram.com/minecraft.wiki/telegra.ph/faceit-cdn → правила typo/word/официальные домены (2026-12-08)

## Этапы
- 2026-12-08 Концепт Koit v1–v4 на Design-канвасе (небо, гаснущие вкладки, Quiet, Guard, громкость, матч)
- 2026-12-08 Имя Solby, решение делать настоящий браузер на Electron
- 2026-12-08 Solby 0.1.0: всё ядро + смоук 19 экранов + тесты 287
- 2026-12-08 Solby 0.1.1: вход в Google
- 2026-12-08 Solby 0.1.2: новая вкладка по его схеме, окна крупнее, аккаунт, фикс полного экрана ◀ сейчас

## Закладки (что где лежит)
- Окно, вкладки, жизненный цикл → src/main/main.js: createWindow, addTab, newView, go, wire, arrived, select, closeTab
- Слой «неба» (поповеры) → main.js: computeLayer, syncLayer, openPop/closePop, overlayAttach; рисование → src/renderer/overlay.js LAYERS{…}
- Рамка (вкладки, адресная строка) → src/renderer/shell.js drawTabs/drawBar, shell.html, ui.css
- Небо и фазы → src/main/sun.js day(); темы → src/renderer/theme.js T{dawn,day,dusk,night}
- Гаснущие вкладки и 04:00 → main.js FADE, maybeRest, pub().fading; «Вчера» → restore, saved.data.yesterday
- Quiet → src/main/quiet.js (+ хуки onBeforeRequest/onHeadersReceived, guardMainFrame)
- Guard → src/main/guard.js BRANDS/HOSTED/BAIT/typo/matchLabel/checkHost; страница → src/pages/blocked.html; карточка → overlay.js guard()
- Загрузки → main.js will-download, finishDownload, dropHeld; карточка → overlay.js dlask()/dl()
- Громкость → src/preload/page.js (Web Audio), main.js applyVolume/setVolume, overlay.js vol()
- Режим матча → main.js enterMatch/exitMatch/sleepTab/wake, src/main/match.js (koffi)
- Разрешения → main.js setupSession (setPermissionRequestHandler, setDisplayMediaRequestHandler), overlay.js perm()
- Новая вкладка → src/pages/today.html/js, page.css; данные → main.js todayData(); «твои сайты» → src/main/tiles.js (top, siteName), значки сайтов → hist.favicon (store.js)
- Аккаунт → main.js checkAccount/refreshAccount/setAccount, on('acct'); рамка → shell.js drawAccount; карточка → overlay.js acct()
- Полный экран → main.js setFullscreen, relayoutShell, exitPageFullscreen, on('layout')
- Клавиши → main.js handleKey · Контекстное меню → pageMenu
- Вход в Google → src/main/signin.js; main.js applySignin, watchSignin, signinRefused, onBeforeSendHeaders в setupSession; page.js (userAgentData в режиме Firefox)
- Тесты → scripts/check.js · Смоук со скриншотами → main.js smoke() + scripts/smoke.js · Тест входа → SOLBY_SIGNIN_TEST=127.0.0.1:порт (локальный сервер вместо Google)
- Сборка → package.json build, build/installer.nsh, .github/workflows/build.yml

## Журнал (новое сверху)
- 2026-12-08 тест ✓ смоук 24 шага (новая вкладка день/ночь, меню, аккаунт вошёл/не вошёл, видео на весь экран и выход); check 312 ✓
- 2026-12-08 ! фикс ✓ навигация после полноэкранного видео: игнор layout в fullscreen + relayoutShell + Esc (main.js, shell.js)
- 2026-12-08 изм кнопка и карточка аккаунта Google (main.js, shell.*, overlay.js, ui.css), значок i-logout
- 2026-12-08 изм меню и все окна крупнее: разделы, переключатели, ширина ×1.18 (overlay.js, ui.css)
- 2026-12-08 ! изм новая вкладка по его схеме: часы, дата/город/восход/закат, горизонт, поиск, твои сайты (pages/today.*, tiles.js)
- 2026-12-08 отзыв: «начальный экран построен некрасиво» + схема; «крупнее, свободнее, понятнее» (меню); «где зайти на аккаунт?»; после видео на весь экран пропала навигация
- 2026-12-08 тест ✓ вход на подмене: вход/редирект туда и обратно/отказ → Firefox; заголовки = navigator; смоук 19 ✓; check 298 ✓
- 2026-12-08 фикс ✗ setUserAgent в will-redirect/did-start-navigation → Chromium перезагружал страницу вместо перехода
- 2026-12-08 ! фикс ✓ вход в Google: signin.js (имя без версии Chrome → режим Firefox при отказе), версия 0.1.1
- 2026-12-08 отзыв: «пишет, что браузер не доверчивый, нельзя зайти на почту» (Gmail)
- 2026-12-08 тест ✓ упакованный linux-dir (asar): страницы, шрифты, Guard работают
- 2026-12-08 тест ✓ npm run smoke (Xvfb 1440×900): 19 шагов, слои menu/quiet/sky/suggest/guard/site/match/summary/y/dlask/perm/find/vol
- 2026-12-08 изм «браузер по умолчанию» (меню, Windows) + installer.nsh (регистрация Capabilities) + CI workflow
- 2026-12-08 ! фикс ✓ опасные загрузки: hold-файл вместо pause (main.js will-download, finishDownload, dropHeld)
- 2026-12-08 фикс ✓ кольца фокуса, тени overlay (M=28), звёзды, затмение, «О сайте» для файлов, пустое «from» в загрузке
- 2026-12-08 изм Guard: бренды-слова, typo(), HOSTED, BAIT, новые бренды (FACEIT, Telegram, WhatsApp, Amazon, Revolut, Binance, PrivatBank, monobank)
- 2026-12-08 изм страницы today/blocked/error, значок (scripts/make-icon.py), package.json build, scripts/check.js
- 2026-12-08 изм ядро: main/store/sun/guard/quiet/match, preload, renderer (shell, overlay, theme, icons, ui.css)
- 2026-12-08 решение Андрий: «Настоящий браузер», имя Solby

## Архив
