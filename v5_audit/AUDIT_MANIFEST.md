# Repository audit manifest (Tradingbot)

Files scanned: 356  |  csv: 11, doc: 27, json: 26, log_jsonl: 58, other: 5, python: 133, test: 48, workflow: 48

## Workflows

| Workflow | Trigger | Scripts run | Secrets | Pushes | Concurrency |
|---|---|---|---|---|---|
| btc_bot.yml | dispatch | btc_bot/turtle_btc.py | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN, TWELVE_DATA_KEY | yes | btc-bot-state |
| btc_sweep.yml | dispatch | btc_bot/sweep_btc.py | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | yes | btc-bot-state |
| download-fx-data.yml | dispatch | convert_dukascopy.py |  |  |  |
| download-fx-history.yml | dispatch | convert_dukascopy.py |  |  |  |
| download-twelvedata.yml | dispatch | ../download_twelvedata.py | TWELVE_DATA_KEY |  |  |
| edge-finder.yml | dispatch | edge_finder.py |  | yes | gbpusd-scanner-edge-finder |
| edge-research.yml | dispatch schedule | edge_finder.py | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | yes | gbpusd-scanner-edge-research |
| investigation.yml | dispatch | live_investigation.py, shadow_investigation.py |  |  | gbpusd-scanner-investigation |
| ledger-backfill.yml | dispatch | backfill_system_ledger.py | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | yes |  |
| live-scan.yml | dispatch | check_layer_imports.py, comms/bus_runner.py, comms/fast_gate.py, comms/inspector.py, comms/state_history.py, ingest.py, scanner_live.py | DATABASE_URL, GROUP_CHAT_ID, TELEGRAM_CHAT_ID, TELEGRAM_TOKEN, TWELVE_DATA_KEY | yes | gbpusd-scanner-live |
| min-scan.yml | dispatch | check_layer_imports.py, ingest.py, min_scanner.py | DATABASE_URL, TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | yes | gbpusd-scanner-min |
| observatory-auditg.yml | dispatch |  |  |  | observatory-auditg |
| observatory-block.yml | dispatch |  |  |  | observatory-block-${{ |
| observatory-crt2.yml | dispatch |  |  |  | observatory-crt2 |
| observatory-crt3.yml | dispatch |  |  |  | observatory-crt3 |
| observatory-data1m.yml | dispatch |  |  |  | observatory-data1m |
| observatory-fetch.yml | dispatch |  | TWELVE_DATA_KEY | yes | observatory-fetch |
| observatory-gates.yml | dispatch |  |  |  | observatory-gates |
| observatory-quant1.yml | dispatch |  |  |  | observatory-quant1 |
| observatory-standards.yml | dispatch |  |  |  | observatory-standards |
| observatory-studya.yml | dispatch |  |  |  | observatory-studya |
| observatory-studyb.yml | dispatch |  |  |  | observatory-studyb |
| observatory-studyc.yml | dispatch |  |  |  | observatory-studyc |
| observatory-studyd.yml | dispatch |  |  |  | observatory-studyd |
| observatory-studye.yml | dispatch |  |  |  | observatory-studye |
| observatory-studyf.yml | dispatch |  |  |  | observatory-studyf |
| observatory-studyg.yml | dispatch |  |  |  | observatory-studyg |
| observatory-studyh.yml | dispatch |  |  |  | observatory-studyh |
| observatory-studyi.yml | dispatch |  |  |  | observatory-studyi |
| observatory-studyj-run.yml | dispatch |  |  |  | observatory-studyj-run |
| observatory-studyj.yml | dispatch |  |  |  | observatory-studyj |
| observatory-studyk.yml | dispatch |  |  |  | observatory-studyk |
| observatory-studyl.yml | dispatch |  |  |  | observatory-studyl |
| observatory-studyn.yml | dispatch |  |  |  | observatory-studyn |
| observatory-wave1.yml | dispatch |  |  |  | observatory-wave1 |
| observatory-wave2.yml | dispatch |  |  |  | observatory-wave2 |
| observatory-wave3.yml | dispatch |  |  |  | observatory-wave3 |
| observatory-wave4.yml | dispatch |  |  |  | observatory-wave4 |
| observatory-wave5.yml | dispatch |  |  |  | observatory-wave5 |
| observatory-wave6.yml | dispatch |  |  |  | observatory-wave6 |
| recover-once.yml | dispatch | /tmp/recover.py |  | yes | gbpusd-scanner-live |
| research-repair-2021-fridays.yml | dispatch |  | TWELVE_DATA_KEY |  |  |
| set-commands.yml | dispatch | comms/set_bot_commands.py | TELEGRAM_TOKEN |  |  |
| signal-watchdog.yml | dispatch |  | GITHUB_TOKEN, TELEGRAM_CHAT_ID, TELEGRAM_TOKEN |  |  |
| stale-run-canceller.yml | dispatch |  | GITHUB_TOKEN |  |  |
| tests.yml | dispatch | check_layer_imports.py, comms/comms_inspector.py |  |  | tests |
| v5-audit.yml | dispatch | v5_audit/audit_repo.py |  | yes | v5-audit |
| yen-fix-paper.yml | dispatch | yen_fix_bot/yen_fix_bot.py | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN, TWELVE_DATA_KEY | yes | yen-fix-paper |

## Python modules (largest first)

| Module | LOC | Funcs/Classes | Imported by | Run by workflow | Env vars | Network | Writes | Purpose (docstring) |
|---|---|---|---|---|---|---|---|---|
| min_scanner.py | 7311 | 155/0 | 3 | min-scan.yml |  | requests, telegram | 9 | min_scanner.py |
| scanner_observation.py | 4959 | 65/11 | 9 |  |  |  | 0 | scanner_observation.py |
| scanner_live.py | 4455 | 39/0 | 2 | live-scan.yml | TWELVE_DATA_KEY | requests, telegram | 6 | scanner_live.py |
| comms/bus_runner.py | 2098 | 75/1 | 21 | live-scan.yml | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | requests, telegram | 0 | bus_runner.py — the I/O edge of BUS. Reads queued Telegram messages, answers them |
| scanner_common.py | 1893 | 28/0 | 13 |  | DIAGNOSTIC_MODE, GROUP_CHAT_ID, TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | requests, telegram | 4 | scanner_common.py |
| market_read.py | 1724 | 20/1 | 1 |  |  |  | 0 | market_read.py — THE single interpretation authority. |
| mil.py | 1613 | 13/8 | 6 |  |  |  | 0 | mil.py — Market Intelligence Layer (MIL) |
| comms/chat.py | 1525 | 79/0 | 6 |  |  |  | 0 | chat.py — the conversation BASICS: understanding an everyday question about the market or about the bot itself, and answering it |
| comms/bus.py | 1288 | 52/2 | 17 |  |  |  | 0 | bus.py — the first BUS wording layer. Pure: text in, text out. No Telegram, no |
| observatory/wave4.py | 1144 | 37/0 | 0 |  |  |  | 0 | observatory/wave4.py |
| comms/market_reconstruct.py | 1090 | 39/0 | 4 |  |  |  | 0 | market_reconstruct.py — "what happened between 8:00 and 8:30?" and "what did price do after my entry?" |
| comms/idea_review.py | 1039 | 53/0 | 2 |  |  |  | 0 | idea_review.py — talking an idea through with you, over several messages, without inventing a single market fact. |
| observatory/studyd.py | 990 | 33/0 | 0 |  |  |  | 0 | observatory/studyd.py |
| comms/bus_adapters.py | 968 | 28/3 | 10 |  |  |  | 0 | bus_adapters.py — persisted records -> Claims/Gaps. A HARD AUTHORITY BOUNDARY, |
| comms/test_converse.py | 964 | 2/9 | 5 |  |  |  | 0 | Run: python test_converse.py — Step 2e: how you type (slang), when you mean (times), plain questions, clarification, |
| edge_finder_lib.py | 857 | 20/0 | 1 |  |  |  | 2 | Edge Finder — periodic, sample-triggered research over the accumulated |
| observatory/studyb.py | 851 | 32/0 | 12 |  |  |  | 0 | observatory/studyb.py |
| observatory/studyc.py | 848 | 28/0 | 8 |  |  |  | 0 | observatory/studyc.py |
| observatory/crt3.py | 815 | 31/0 | 0 |  |  |  | 0 | observatory/crt3.py |
| comms/bus_contract.py | 812 | 18/11 | 12 |  |  |  | 0 | bus_contract.py — the BUS contract. No wording, no Telegram, no market logic. |
| observatory/studyf.py | 787 | 30/0 | 0 |  |  |  | 0 | observatory/studyf.py |
| comms/user_catalog.py | 772 | 10/1 | 15 |  |  | telegram | 0 | user_catalog.py — the User Catalog, v1. HEADLESS: no Telegram, no wording, no |
| comms/inspector.py | 765 | 27/0 | 5 | live-scan.yml |  |  | 1 | inspector.py — an independent observer that audits the bot from OUTSIDE its decision flow. |
| comms/stress_chat.py | 721 | 19/1 | 0 |  |  |  | 4 | stress_chat.py — the CONVERSATION-BASICS stress round (30 Oct). The aim is to BREAK chat.py, not to confirm it. Nothing here is a hand-picked |
| observatory/studye.py | 692 | 27/0 | 0 |  |  |  | 0 | observatory/studye.py |
| observatory/wave1.py | 692 | 19/1 | 0 |  |  |  | 1 | observatory/wave1.py |
| observatory/studyg.py | 663 | 26/0 | 0 |  |  |  | 0 | observatory/studyg.py |
| system_ledger.py | 645 | 26/0 | 2 |  |  |  | 1 | SYSTEM OVERVIEW LEDGER — per system-overview-ledger-schema.md (design doc, |
| observatory/studya.py | 640 | 26/0 | 8 |  |  |  | 0 | observatory/studya.py |
| comms/converse.py | 632 | 16/0 | 5 |  |  |  | 0 | converse.py — reading a plain message ("wah is price doing rn?", "what happened by 8:30", "what did we talk about |
| observatory/wave2.py | 630 | 14/1 | 0 |  |  |  | 0 | observatory/wave2.py |
| btc_bot/data/test_btc_bot.py | 620 | 11/8 | 2 |  |  | telegram, urllib | 2 |  |
| btc_bot/test_btc_bot.py | 620 | 11/8 | 0 |  |  | telegram, urllib | 2 |  |
| comms/tradetalk.py | 619 | 33/0 | 3 |  |  |  | 0 | tradetalk.py — talking a trade through, in your own words, one turn at a time. |
| scanner_integrity.py | 616 | 16/1 | 1 |  |  |  | 1 | scanner_integrity.py |
| observatory/quant1.py | 614 | 19/1 | 0 |  |  |  | 0 | observatory/quant1.py |
| observatory/studyi.py | 614 | 19/0 | 0 |  |  |  | 0 | Observatory — STUDY I, STAGE 1: COUNTS-ONLY GATE (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| investigation_lib.py | 605 | 26/0 | 3 |  |  |  | 0 | Shared library for shadow_investigation.py and live_investigation.py. |
| btc_bot/btc_report.py | 593 | 31/0 | 8 |  |  |  | 0 | btc_report.py: ALL the wording. The engine, the scan and the bank return facts; this module turns them into |
| comms/case_reconstruct.py | 590 | 16/0 | 2 |  |  |  | 0 | case_reconstruct.py — Step 2d: an EVIDENCE AUDIT of one logged case. Pure: ledger + stdlib. It reads records it is |
| brain.py | 581 | 8/0 | 3 |  |  |  | 0 | STEP 2 REDUCTION (2026-09-30, communication rebuild, per chat): this file |
| observatory/studyh.py | 581 | 21/0 | 0 |  |  |  | 0 | Observatory — Study H: "buy low, sell high" range definitions (GBPUSD, 5m, development data only). |
| comms/comms_inspector.py | 561 | 22/1 | 1 | tests.yml |  | requests | 1 | comms_inspector.py — the Comms Integrity Inspector. READ-ONLY. |
| research_lab.py | 560 | 11/0 | 0 |  |  |  | 0 | research_lab.py |
| comms/test_inspector.py | 559 | 3/8 | 1 |  |  |  | 0 | Run: python test_inspector.py — the Inspector, including MUTATION TESTS: deliberately corrupt a healthy |
| edge_finder.py | 556 | 7/0 | 0 | edge-finder.yml, edge-research.yml | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN | requests, telegram | 4 | Edge Finder — periodic research cycle over the Trade Investigation |
| observatory/gates.py | 550 | 18/0 | 0 |  |  |  | 0 | observatory/gates.py |
| comms/chat_policy.py | 524 | 29/0 | 3 |  |  | requests, telegram | 0 | chat_policy.py — what the bot says when a message is a TEST OF ITS BOUNDARIES or a request for general trading reasoning, rather than a question about its recor |
| observatory/wave5.py | 524 | 14/1 | 0 |  |  |  | 0 | observatory/wave5.py |
| observatory/wave6.py | 522 | 17/1 | 0 |  |  |  | 0 | observatory/wave6.py |
| btc_bot/data/btc_report.py | 520 | 26/0 | 0 |  |  |  | 0 | btc_report.py: ALL the wording. The engine, the scan and the bank return facts; this module turns them into |
| observatory/studyj.py | 517 | 15/0 | 0 |  |  |  | 0 | Observatory — STUDY J, STAGE 1: THE SWEEP -> CONFIRMATION -> POI -> TRIGGER LADDER, COUNTS ONLY (GBPUSD, development data only). Read-only. The holdout stays se |
| btc_bot/data/turtle_btc.py | 514 | 21/0 | 7 | btc_bot.yml | ACCOUNTS_FILE, ATR_LEN, ATR_MULT, CLOSE, DAILY_REPORT_HOUR_UTC, DATA_DIR, DISPLAY_TZ, INTERVAL_MIN, M, MAX_CATCHUP_HOURS, N, REOPEN, SCAN_EVERY_MIN, SYMBOL, TELEGRAM_API_BASE, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, TWELVE_DATA_API_KEY, TWELVE_DATA_BASE | telegram, urllib | 2 | Turtle Breakout BTC bot: the runner.  Port of the "Turtle Breakout - Revelio" Pine v6 indicator, long AND short, |
| btc_bot/turtle_btc.py | 514 | 21/0 | 0 | btc_bot.yml | ACCOUNTS_FILE, ATR_LEN, ATR_MULT, CLOSE, DAILY_REPORT_HOUR_UTC, DATA_DIR, DISPLAY_TZ, INTERVAL_MIN, M, MAX_CATCHUP_HOURS, N, REOPEN, SCAN_EVERY_MIN, SYMBOL, TELEGRAM_API_BASE, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, TWELVE_DATA_API_KEY, TWELVE_DATA_BASE | telegram, urllib | 2 | Turtle Breakout BTC bot: the runner.  Port of the "Turtle Breakout - Revelio" Pine v6 indicator, long AND short, |
| comms/test_chat.py | 509 | 2/9 | 4 |  |  |  | 0 | Run: python test_chat.py — the conversation basics: wording variations land on the same ability, every number is checked against an |
| research_dataset.py | 509 | 12/1 | 1 |  |  |  | 0 | research_dataset.py |
| observatory/standards.py | 502 | 18/1 | 0 |  |  |  | 0 | Observatory — PROGRAM STANDARDS (GBPUSD). Read-only. The holdout stays sealed. |
| observatory/studyl.py | 494 | 20/0 | 0 |  |  |  | 0 | Observatory — STUDY L, STAGE 1: THE HEIKIN ASHI PULLBACK-EXHAUSTION PATTERN, COUNTS ONLY (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| quarantine/studyl.py | 493 | 20/0 | 0 |  |  |  | 0 | Observatory — STUDY L, STAGE 1: THE HEIKIN ASHI PULLBACK-EXHAUSTION PATTERN, COUNTS ONLY (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| observatory/fetch.py | 484 | 14/4 | 0 |  | TWELVE_DATA_KEY | requests, urllib | 1 | observatory/fetch.py |
| btc_bot/data/test_btc_new.py | 480 | 5/5 | 0 |  |  |  | 1 | Tests for the statistics, journal, BTC commands, history download and the gap-free recording. |
| btc_bot/test_btc_new.py | 480 | 5/5 | 0 |  |  |  | 1 | Tests for the statistics, journal, BTC commands, history download and the gap-free recording. |
| observatory/crt2.py | 467 | 14/0 | 0 |  |  |  | 0 | observatory/crt2.py |
| comms/stress_hard.py | 463 | 2/1 | 1 |  | NC, NE, ONLY, SEED, SHOW |  | 3 | stress_hard.py — the HARD round (23 Oct). Not hand-picked phrasings: generated attacks, run against REAL saved scans (tests_data_live/). |
| check_layer_imports.py | 432 | 3/0 | 0 | live-scan.yml, min-scan.yml, tests.yml |  |  | 0 | check_layer_imports.py — enforces the scanner's one-way dependency rule |
| observatory/auditg.py | 422 | 15/0 | 0 |  |  |  | 1 | Observatory — Audit of the extended history and of Study G (GBPUSD, 5m, development data only). Read-only. The holdout stays sealed. |
| observatory/studyi_run.py | 410 | 15/0 | 0 |  |  |  | 0 | Observatory — STUDY I, STAGE 2: THE FROZEN PRIMARY TEST (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| comms/test_bus_adapters.py | 400 | 3/8 | 0 |  |  | requests, urllib | 1 | Run: python test_bus_adapters.py  (needs mil.py, ledger.py, user_catalog.py, bus_contract.py, |
| comms/blind_eval.py | 398 | 16/1 | 1 |  |  |  | 2 | blind_eval.py — a runner for an INDEPENDENT test of the conversation layer. It does not judge anything. It runs someone else's prompts through the real bot, |
| observatory/studyj_run.py | 382 | 14/0 | 0 |  |  |  | 0 | Observatory — STUDY J, STAGE 2: THE FROZEN LADDER TEST (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| comms/test_idea.py | 377 | 3/8 | 1 |  | TELEGRAM_TOKEN, TWELVE_DATA_KEY | requests, telegram | 1 | test_idea.py — talking an idea through. The friend's five scenarios (25 Oct) run against REAL saved scans (tests_data_live/), plus measurable properties of the |
| comms/test_case_reconstruct.py | 374 | 3/4 | 0 |  |  |  | 6 | Run: python test_case_reconstruct.py — Step 2d: the case reconstruction is an EVIDENCE AUDIT. |
| observatory/wave3.py | 370 | 12/0 | 0 |  |  |  | 0 | observatory/wave3.py |
| btc_bot/btc_commands.py | 363 | 3/1 | 5 |  |  |  | 0 | btc_commands.py: the BTC bot's commands. No network and no market data: it reads the files the scheduled runner |
| btc_bot/data/btc_commands.py | 363 | 3/1 | 0 |  |  |  | 0 | btc_commands.py: the BTC bot's commands. No network and no market data: it reads the files the scheduled runner |
| btc_bot/btc_bank.py | 361 | 6/2 | 11 |  |  |  | 1 | btc_bank.py: the Bank. Account settings, position sizing and an append-only ledger. No wording, no network. |
| btc_bot/data/btc_bank.py | 359 | 6/2 | 0 |  |  |  | 1 | btc_bank.py: the Bank. Account settings, position sizing and an append-only ledger. No wording, no network. |
| worldstate.py | 355 | 3/0 | 1 |  |  |  | 0 | worldstate.py |
| observatory/clean.py | 353 | 10/0 | 0 |  | OBS_WINDOW |  | 1 | observatory/clean.py |
| comms/test_state_history.py | 342 | 2/9 | 0 |  |  |  | 1 | Run: python test_state_history.py -- the per-scan state history: what is written, what is never written, |
| comms/test_bus.py | 340 | 1/10 | 0 |  |  |  | 0 | Run: python test_bus.py  — BUS wording, routing, the audit gate, adversarial cases, act commands. |
| comms/test_bus_quiet.py | 325 | 2/5 | 0 |  |  |  | 1 | Run: python test_bus_quiet.py — quiet mode: /quiet, /loud, held messages, the one summary, the critical bypass, |
| comms/test_ledger_catalog.py | 318 | 0/4 | 0 |  |  |  | 2 | Run: python test_ledger_catalog.py   (stdlib only; exits non-zero on failure) |
| btc_bot/btc_engine.py | 317 | 6/5 | 17 |  |  |  | 0 | btc_engine.py: Turtle Breakout engine, long AND short. Pure logic: no network, no files, no wording. |
| btc_bot/data/btc_engine.py | 317 | 6/5 | 0 |  |  |  | 0 | btc_engine.py: Turtle Breakout engine, long AND short. Pure logic: no network, no files, no wording. |
| btc_bot/btc_scan.py | 316 | 15/0 | 8 |  |  |  | 0 | btc_scan.py: what the chart is doing, technically and fundamentally. FACTS ONLY. |
| btc_bot/data/btc_scan.py | 316 | 15/0 | 0 |  |  |  | 0 | btc_scan.py: what the chart is doing, technically and fundamentally. FACTS ONLY. |
| comms/test_bus_runner.py | 311 | 0/6 | 1 |  |  |  | 1 | Run: python test_bus_runner.py — the runner end to end, over the REAL state.json fixture, with a fake Telegram. |
| comms/test_comms_inspector.py | 305 | 2/6 | 0 |  |  |  | 0 | Run: python test_comms_inspector.py — the Comms Integrity Inspector, proven the only way an inspector can be: by BREAKING things on |
| observatory/studyk.py | 300 | 10/0 | 0 |  |  |  | 0 | Observatory — STUDY K, STAGE 1: ENTRY TIMING AND RETRACEMENT-AREA SELECTION, COUNTS ONLY (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| shadow_investigation.py | 299 | 2/0 | 0 | investigation.yml |  |  | 2 | Shadow experiment investigation — condition-level reconstruction for any |
| data1m.py | 293 | 12/0 | 0 |  |  | requests | 1 | observatory/data1m.py |
| observatory/data1m.py | 293 | 12/0 | 0 |  |  | requests | 1 | observatory/data1m.py |
| test_mil_mutations.py | 292 | 11/0 | 0 |  |  |  | 0 | test_mil_mutations.py |
| comms/research_objects.py | 280 | 14/0 | 4 |  |  |  | 0 | research_objects.py — PHASE 1 of the catalog's research engine (design: BLUEPRINT section 11). |
| test_momentum_read.py | 280 | 4/5 | 0 |  |  | requests | 0 | Run: python test_momentum_read.py — the momentum.state calculation on SYNTHETIC data only (no history has been |
| comms/test_bus_signals.py | 269 | 3/6 | 3 |  |  | telegram | 3 | Run: python test_bus_signals.py — fired signals through BUS, behind the BUS_SIGNALS flag. |
| yen_fix_bot/yen_fix_bot.py | 268 | 18/0 | 0 | yen-fix-paper.yml | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN, TWELVE_API_KEY, TWELVE_DATA_KEY | requests, telegram | 3 | Yen-fix PAPER trader + journal.   Short USDJPY at 09:55 Tokyo (00:55 UTC), close 10:30 Tokyo (01:30 UTC), settlement days only. |
| ingest.py | 258 | 8/0 | 0 | live-scan.yml, min-scan.yml | DATABASE_URL |  | 0 | ingest.py (Postgres / Supabase version) |
| recover_direction_state.py | 254 | 11/0 | 0 |  |  |  | 2 | Recovery / quarantine tool for the 2026-09-28 stale-bias promotion incident. |
| comms/plainwords.py | 245 | 16/0 | 5 |  |  |  | 0 | plainwords.py — the engine's closed vocabulary, in ordinary words. Pure stdlib; imports nothing from this codebase; holds no facts. |
| comms/test_bus_contract.py | 241 | 2/5 | 0 |  |  |  | 0 | Run: python test_bus_contract.py  (stdlib only). Includes the eight |
| comms/attack_inspector.py | 237 | 14/0 | 0 |  | BASELINE |  | 0 | attack_inspector.py — attack the integrity inspector itself (24 Oct). The inspector is the thing that makes the bot say "all clear" or raise an |
| momentum_read.py | 232 | 13/0 | 3 |  |  |  | 0 | momentum_read.py — momentum.state: a MEASURED description of recent price movement on one timeframe. |
| comms/ledger.py | 230 | 13/1 | 34 |  |  |  | 2 | ledger.py — append-only, bitemporal event ledger. Stdlib only. A leaf: it |
| observatory/studyn.py | 227 | 9/0 | 0 |  |  |  | 0 | Observatory — STUDY N, STAGE 1: THE EMA PULLBACK AS A REACTION LEVEL, COUNTS ONLY (GBPUSD, development data only). Read-only. The holdout stays sealed. |
| market_awareness/test_awareness.py | 224 | 3/5 | 1 |  |  |  | 0 |  |
| comms/timeref.py | 223 | 7/1 | 8 |  |  |  | 0 | timeref.py — turn "by 8:30", "between 8 and 8:30", "after the 8:30 break", "Tuesday", "yesterday" into a time window. |
| signal_outcomes.py | 220 | 8/0 | 0 |  |  |  | 0 | signal_outcomes.py — resolve undelivered-signal records into outcomes, |
| comms/test_bus_taken.py | 217 | 1/3 | 2 |  |  |  | 1 | Run: python test_bus_taken.py — /taken and /skip (roadmap Phase A): the user's answer to a fired signal. |
| comms/test_tradetalk.py | 215 | 1/2 | 0 |  |  |  | 0 | Talking a trade through: the user describes it in her own words with PRICES (never pips); the bot asks, points things out, and logs only after a yes. |
| observatory/measure.py | 208 | 7/1 | 0 |  |  |  | 0 | observatory/measure.py |
| comms/state_history.py | 205 | 12/0 | 3 | live-scan.yml |  |  | 0 | state_history.py -- the per-scan history of the engine's state (Phase C item 7). |
| comms/informal.py | 203 | 5/0 | 7 |  |  |  | 0 | informal.py — understanding how you actually type, WITHOUT ever changing what you said. Pure stdlib; imports nothing |
| router/bot_router.py | 203 | 1/3 | 1 |  |  | telegram | 1 | bot_router.py: one Telegram chat, several bots, one switch. |
| comms/quiet_mode.py | 202 | 8/0 | 3 |  |  |  | 0 | quiet_mode.py — the user's "mute the automated pushes for a while" switch. Pure: stdlib + ledger. No Telegram, no |
| btc_bot/sweep_btc.py | 191 | 8/0 | 0 | btc_sweep.yml | TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID | telegram | 0 | sweep_btc.py: a ONE-OFF side-by-side test of different breakout / exit windows on the stored candles. |
| btc_bot/data/test_btc_props.py | 189 | 2/4 | 0 |  |  |  | 0 | Property tests: the maths checked against independent brute-force recomputation on many random cases. |
| btc_bot/test_btc_props.py | 189 | 2/4 | 0 |  |  |  | 0 | Property tests: the maths checked against independent brute-force recomputation on many random cases. |
| market_awareness/awareness.py | 189 | 9/0 | 0 |  |  |  | 0 | awareness.py - market-awareness measurements for GBPUSD from HOURLY candles. RESEARCH, read-only. |
| comms/test_bus_investigate.py | 187 | 0/3 | 0 |  |  | telegram | 0 | Run: python test_bus_investigate.py — /investigate (roadmap Step 2a). The worksheet is read back from the ledger, |
| comms/test_research_objects.py | 185 | 1/3 | 0 |  |  |  | 0 | Run: python test_research_objects.py — research engine phase 1 (objects + rules; no randomness). |
| btc_bot/data/test_btc_net.py | 181 | 0/2 | 0 |  |  | telegram, urllib | 0 | The real urllib code paths (Twelve Data and Telegram) exercised against local fake HTTP servers. |
| btc_bot/test_btc_net.py | 181 | 0/2 | 0 |  |  | telegram, urllib | 0 | The real urllib code paths (Twelve Data and Telegram) exercised against local fake HTTP servers. |
| comms/guard.py | 163 | 7/0 | 3 |  |  |  | 0 | guard.py — the last check before anything is said to you. "Think before you talk." |
| comms/conversation_search.py | 159 | 13/0 | 2 |  |  |  | 0 | conversation_search.py — "what did we talk about on Tuesday?" Pure: ledger + stdlib. Reads records it is handed. |
| comms/test_bus_questions.py | 159 | 0/4 | 0 |  |  | telegram | 0 | Run: python test_bus_questions.py — research questions from Telegram (roadmap Step 2c, stages 1 and 2). |
| test_detect_bos_impulse.py | 151 | 6/0 | 0 |  |  |  | 0 | Unit tests for detect_bos_impulse() — the fractal-based dominant-leg |
| comms/chat_records.py | 150 | 8/1 | 4 |  |  |  | 0 | chat_records.py — the only place the conversation basics read files: the candle logs, the scan/signal/shadow/case logs, the BUS ledger rows and |
| btc_bot/btc_journal.py | 147 | 5/1 | 4 |  |  |  | 1 | btc_journal.py: what Nelly ACTUALLY took and closed on her demo, as opposed to what the bot signalled. |
| btc_bot/data/btc_journal.py | 147 | 5/1 | 0 |  |  |  | 1 | btc_journal.py: what Nelly ACTUALLY took and closed on her demo, as opposed to what the bot signalled. |
| btc_bot/btc_stats.py | 145 | 8/0 | 9 |  |  |  | 1 | btc_stats.py: performance statistics. Pure functions: no files, no network, no wording (btc_report words them). |
| btc_bot/data/btc_stats.py | 145 | 8/0 | 0 |  |  |  | 1 | btc_stats.py: performance statistics. Pure functions: no files, no network, no wording (btc_report words them). |
| regression_sweep.py | 144 | 3/3 | 0 |  | TELEGRAM_CHAT_ID, TELEGRAM_TOKEN, TWELVE_DATA_KEY | requests | 3 |  |
| comms/battery.py | 141 | 0/1 | 1 |  |  |  | 1 | battery.py — the break-it battery. Held-out phrasings (typos, pidgin, compound, follow-ups, traps) run through the real runner against a fixed |
| router/test_bot_router.py | 136 | 1/1 | 0 |  |  |  | 2 |  |
| live_investigation.py | 134 | 1/0 | 0 | investigation.yml |  |  | 2 | Live trade investigation — condition-level reconstruction for actual |
| comms/test_bus_know.py | 125 | 0/3 | 0 |  |  | telegram | 0 | Run: python test_bus_know.py — /know (roadmap Step 2b): recording what the user says they know. Raw words verbatim, |
| market_awareness/overlap_check.py | 123 | 6/0 | 0 |  |  |  | 1 | overlap_check.py - development-period MEASUREMENT CONSTRUCTION check. RESEARCH, read-only. No regime labels, no thresholds, no outcomes. |
| comms/test_bus_review_fresh.py | 117 | 0/2 | 0 |  |  |  | 0 | Run: python test_bus_review_fresh.py — REGRESSION for a live failure (2026-10-16): after /logtrade, a bare /review answered |
| backfill_system_ledger.py | 114 | 2/0 | 0 | ledger-backfill.yml |  |  | 0 | ONE-OFF BACKFILL — per chat, 2026-08-23: builds the FULL historical |
| validate_weights.py | 114 | 1/0 | 0 |  |  |  | 0 | validate_weights.py |
| yen_fix_bot/jp_calendar.py | 112 | 9/0 | 1 |  |  |  | 0 | Japanese holidays + the 'settlement day' rule used in the backtest. |
| rebuild_shadow_stats.py | 109 | 1/0 | 0 |  |  |  | 1 | rebuild_shadow_stats.py |
| test_leg_age.py | 107 | 2/3 | 0 |  |  |  | 0 | Run: python test_leg_age.py -- Phase C item 1: leg maturity label, its wiring, and mutation tests. |
| calibrate_threshold.py | 100 | 1/0 | 0 |  |  |  | 0 | calibrate_threshold.py |
| comms/test_chat_isolation.py | 100 | 0/2 | 0 |  | TELEGRAM_CHAT_ID | requests, telegram | 0 | test_chat_isolation.py — who is allowed to talk to the bot (independent review, 25 Oct). |
| build_trade_log_scanner.py | 97 | 1/0 | 0 |  |  |  | 2 | build_trade_log_scanner.py |
| comms/fast_gate.py | 97 | 4/0 | 1 | live-scan.yml | GITHUB_OUTPUT, GITHUB_STEP_SUMMARY, TELEGRAM_TOKEN | telegram, urllib | 2 | fast_gate.py — decides, in a couple of seconds, whether THIS trigger should run the full scan job. |
| btc_bot/btc_history.py | 96 | 4/0 | 5 |  |  |  | 1 | btc_history.py: download a long stretch of candles and keep it as a CSV, so a replay can start from months of data |
| comms/battery_regression.py | 96 | 0/1 | 1 |  |  |  | 1 | battery_regression.py — the friend's review cases (22 Oct), kept as permanent regression tests against REAL saved scans (tests_data_live/). |
| comms/set_bot_commands.py | 95 | 2/0 | 2 | set-commands.yml | TELEGRAM_TOKEN | telegram, urllib | 0 | set_bot_commands.py — sets the "/" menu you see in Telegram's private chat with ValleyBot (Telegram's setMyCommands). |
| market_awareness/audit_research_dataset.py | 94 | 5/0 | 0 |  |  |  | 1 | audit_research_dataset.py - READ-ONLY audit of the Research Lab candle files (observatory_data/raw) against the live logs. |
| comms/test_fast_gate.py | 92 | 1/4 | 0 |  | GITHUB_OUTPUT, GITHUB_STEP_SUMMARY, TELEGRAM_TOKEN |  | 0 |  |
| btc_bot/data/btc_history.py | 88 | 4/0 | 0 |  |  |  | 1 | btc_history.py: download a long stretch of candles and keep it as a CSV, so a replay can start from months of data |
| set_group_commands.py | 87 | 1/0 | 0 |  | GROUP_CHAT_ID, TELEGRAM_TOKEN | requests, telegram | 0 | set_group_commands.py |
| comms/test_bot_menu.py | 86 | 2/2 | 0 |  |  | telegram | 0 | Run: python test_bot_menu.py — the Telegram "/" menu and /help cannot drift from the commands the bot really answers. |
| comms/test_blind_eval.py | 79 | 0/1 | 0 |  |  |  | 2 | The blind-test runner keeps evidence honestly. These tests use a small made-up world, never the author's prompts. |
| comms/voice.py | 79 | 7/0 | 4 |  |  |  | 0 | voice.py — how ValleyBot SOUNDS. Pure stdlib; imports nothing from this codebase; holds no facts. |
| comms/test_clarify.py | 77 | 0/2 | 0 |  |  |  | 0 | When the bot doesn't understand, it asks what you meant (from a FIXED list), and learns your phrasing only after a yes. |
| dedupe_shadow_log.py | 74 | 1/0 | 0 |  |  |  | 1 | dedupe_shadow_log.py |
| repair_logged_counts.py | 71 | 1/0 | 0 |  |  |  | 1 | repair_logged_counts.py |
| comms/clarify.py | 70 | 4/0 | 2 |  |  |  | 0 | clarify.py — when the bot does not understand a message, it ASKS what you meant instead of a generic "didn't catch that", and can learn your phrasing. |
| comms/test_battery.py | 69 | 0/6 | 0 |  | NC, NE, ONLY |  | 4 | Runs the break-it battery (battery.py) and fails on any case that does not pass, naming it. |
| test_bias_window.py | 67 | 2/2 | 0 |  |  |  | 0 | Pins the 26 Oct 2026 finding: the bias leg origin (= invalidation level) |
| comms/test_plainwords.py | 65 | 0/3 | 0 |  |  |  | 0 | plainwords + guard: every engine code has a registered meaning, no facts hide in the registry, the guard's hard rules hold. |
| comms/stress_idea.py | 55 | 0/1 | 0 |  | NC, SEED |  | 1 | stress_idea.py — random multi-turn idea conversations on REAL saved scans. Checks every reply: no code words, no endorsement or forecast, <=1 question, |
| comms/test_stress_fixes.py | 54 | 0/1 | 0 |  |  |  | 0 | Pins the bugs the hard round found (23 Oct), each with the smallest case that failed. |
| comms/audit_real_1h_flip.py | 48 | 0/0 | 0 |  |  |  | 0 | audit_real_1h_flip.py — traces REAL 1-hour leg flips from the engine's saved history to what the bot reports. Kept separate from the planted-flip test. |
| download_twelvedata.py | 47 | 1/0 | 0 | download-twelvedata.yml | TWELVE_API_KEY | requests | 1 | Optional: download from Twelve Data (free key: twelvedata.com/register) in your existing file format. |
| leg_age.py | 45 | 1/0 | 2 |  |  |  | 0 | leg_age.py -- engine-owned, pure classification of how mature the owned leg is. |
| test_leg_survival.py | 43 | 2/1 | 0 |  |  |  | 0 | Pins the survival-check retrace bug (27 Oct 2026). Run next to scanner_observation.py. |
| convert_dukascopy.py | 38 | 2/0 | 0 | download-fx-data.yml, download-fx-history.yml |  |  | 1 | Convert dukascopy-node JSON output into the same JSONL layout as your GBPUSD files: |
| market_awareness/test_overlap_check.py | 35 | 0/1 | 0 |  |  |  | 0 |  |
| market_awareness/compare_repair.py | 33 | 1/0 | 0 |  |  |  | 1 | compare_repair.py - READ-ONLY. Compares a separately fetched 1h repair file with the original Research Lab 1h file for a date range. |
| test_consolidation_gate.py | 32 | 2/1 | 0 |  |  |  | 0 | Pins: a reversal seen right after CONSOLIDATION faces the same size gate as one seen from BULLISH/BEARISH. |
| comms/chat_wording_samples.py | 24 | 0/0 | 2 |  |  |  | 0 | chat_wording_samples.py — phrasings written fresh (not by the stress generators) for each everyday-question ability. Data only; shared by stress_chat.py and tes |
| market_awareness/test_compare_repair.py | 19 | 2/1 | 0 |  |  |  | 0 |  |
| market_awareness/ema_window_comparison.py | 16 | 0/0 | 0 |  |  |  | 0 | ema_window_comparison.py - RESEARCH ONLY. How different is an EMA(100) of the hourly close computed on a short trailing window (as the live engine |
| market_awareness/__init__.py | 15 | 0/0 | 0 |  |  |  | 0 | market_awareness - the independent GBPUSD market-awareness research body (hourly candles). |
| observatory/__init__.py | 9 | 0/0 | 0 |  |  |  | 0 | observatory — the independent GBPUSD market-research body. |

## Internal import graph (module -> imports)

- `backfill_system_ledger.py` -> `scanner_common.py`, `system_ledger.py`
- `btc_bot/btc_commands.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_journal.py`, `btc_bot/btc_report.py`, `btc_bot/btc_stats.py`
- `btc_bot/btc_history.py` -> `btc_bot/btc_engine.py`
- `btc_bot/btc_report.py` -> `btc_bot/btc_engine.py`, `btc_bot/btc_scan.py`
- `btc_bot/btc_scan.py` -> `btc_bot/btc_engine.py`
- `btc_bot/data/btc_commands.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_journal.py`, `btc_bot/btc_report.py`, `btc_bot/btc_stats.py`
- `btc_bot/data/btc_history.py` -> `btc_bot/btc_engine.py`
- `btc_bot/data/btc_report.py` -> `btc_bot/btc_engine.py`, `btc_bot/btc_scan.py`
- `btc_bot/data/btc_scan.py` -> `btc_bot/btc_engine.py`
- `btc_bot/data/test_btc_bot.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_report.py`, `btc_bot/btc_scan.py`, `btc_bot/data/turtle_btc.py`
- `btc_bot/data/test_btc_net.py` -> `btc_bot/data/turtle_btc.py`
- `btc_bot/data/test_btc_new.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_commands.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_history.py`, `btc_bot/btc_report.py`, `btc_bot/btc_stats.py`, `btc_bot/data/test_btc_bot.py`, `btc_bot/data/turtle_btc.py`
- `btc_bot/data/test_btc_props.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_scan.py`, `btc_bot/btc_stats.py`
- `btc_bot/data/turtle_btc.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_commands.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_history.py`, `btc_bot/btc_journal.py`, `btc_bot/btc_report.py`, `btc_bot/btc_scan.py`, `btc_bot/btc_stats.py`
- `btc_bot/sweep_btc.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_history.py`, `btc_bot/btc_stats.py`, `btc_bot/data/turtle_btc.py`
- `btc_bot/test_btc_bot.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_report.py`, `btc_bot/btc_scan.py`, `btc_bot/data/turtle_btc.py`
- `btc_bot/test_btc_net.py` -> `btc_bot/data/turtle_btc.py`
- `btc_bot/test_btc_new.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_commands.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_history.py`, `btc_bot/btc_report.py`, `btc_bot/btc_stats.py`, `btc_bot/data/test_btc_bot.py`, `btc_bot/data/turtle_btc.py`
- `btc_bot/test_btc_props.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_scan.py`, `btc_bot/btc_stats.py`
- `btc_bot/turtle_btc.py` -> `btc_bot/btc_bank.py`, `btc_bot/btc_commands.py`, `btc_bot/btc_engine.py`, `btc_bot/btc_history.py`, `btc_bot/btc_journal.py`, `btc_bot/btc_report.py`, `btc_bot/btc_scan.py`, `btc_bot/btc_stats.py`
- `comms/attack_inspector.py` -> `comms/inspector.py`, `comms/test_inspector.py`
- `comms/audit_real_1h_flip.py` -> `comms/bus_runner.py`, `comms/ledger.py`, `comms/market_reconstruct.py`
- `comms/battery.py` -> `comms/test_converse.py`
- `comms/battery_regression.py` -> `comms/test_converse.py`
- `comms/blind_eval.py` -> `comms/bus_runner.py`, `comms/converse.py`, `comms/ledger.py`
- `comms/bus.py` -> `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/informal.py`, `comms/ledger.py`, `comms/plainwords.py`, `comms/voice.py`
- `comms/bus_adapters.py` -> `comms/bus_contract.py`, `comms/ledger.py`
- `comms/bus_contract.py` -> `comms/ledger.py`
- `comms/bus_runner.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/case_reconstruct.py`, `comms/chat.py`, `comms/chat_policy.py`, `comms/chat_records.py`, `comms/clarify.py`, `comms/conversation_search.py`, `comms/converse.py`, `comms/guard.py`, `comms/idea_review.py`, `comms/informal.py`, `comms/ledger.py`, `comms/market_reconstruct.py`, `comms/plainwords.py`, `comms/quiet_mode.py`, `comms/timeref.py`, `comms/tradetalk.py`, `comms/user_catalog.py`, `comms/voice.py`
- `comms/case_reconstruct.py` -> `comms/ledger.py`, `comms/timeref.py`, `comms/voice.py`
- `comms/chat.py` -> `comms/timeref.py`
- `comms/chat_policy.py` -> `comms/chat_records.py`
- `comms/clarify.py` -> `comms/chat.py`
- `comms/comms_inspector.py` -> `comms/bus.py`, `comms/bus_runner.py`, `comms/ledger.py`, `comms/set_bot_commands.py`
- `comms/conversation_search.py` -> `comms/ledger.py`, `comms/timeref.py`
- `comms/converse.py` -> `comms/chat.py`, `comms/chat_policy.py`, `comms/informal.py`, `comms/timeref.py`, `comms/tradetalk.py`
- `comms/idea_review.py` -> `comms/plainwords.py`
- `comms/inspector.py` -> `comms/ledger.py`, `mil.py`
- `comms/market_reconstruct.py` -> `comms/ledger.py`, `comms/timeref.py`
- `comms/quiet_mode.py` -> `comms/ledger.py`
- `comms/research_objects.py` -> `comms/ledger.py`
- `comms/state_history.py` -> `comms/ledger.py`
- `comms/stress_chat.py` -> `comms/bus_runner.py`, `comms/chat.py`, `comms/chat_records.py`, `comms/chat_wording_samples.py`, `comms/converse.py`, `comms/guard.py`, `comms/informal.py`, `comms/test_chat.py`, `comms/user_catalog.py`, `scanner_common.py`
- `comms/stress_hard.py` -> `comms/test_converse.py`
- `comms/stress_idea.py` -> `comms/test_idea.py`
- `comms/test_battery.py` -> `comms/battery.py`, `comms/battery_regression.py`, `comms/stress_hard.py`
- `comms/test_blind_eval.py` -> `comms/blind_eval.py`, `comms/test_chat.py`
- `comms/test_bot_menu.py` -> `comms/bus.py`, `comms/bus_runner.py`, `comms/quiet_mode.py`, `comms/set_bot_commands.py`
- `comms/test_bus.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/ledger.py`, `comms/research_objects.py`, `comms/user_catalog.py`
- `comms/test_bus_adapters.py` -> `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/ledger.py`, `comms/research_objects.py`, `comms/user_catalog.py`, `mil.py`
- `comms/test_bus_contract.py` -> `comms/bus.py`, `comms/bus_contract.py`, `comms/ledger.py`, `comms/user_catalog.py`
- `comms/test_bus_investigate.py` -> `comms/bus.py`, `comms/bus_runner.py`, `comms/ledger.py`, `comms/user_catalog.py`
- `comms/test_bus_know.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_runner.py`, `comms/ledger.py`, `comms/user_catalog.py`
- `comms/test_bus_questions.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_runner.py`, `comms/ledger.py`, `comms/research_objects.py`, `comms/user_catalog.py`
- `comms/test_bus_quiet.py` -> `comms/bus.py`, `comms/bus_runner.py`, `comms/inspector.py`, `comms/ledger.py`, `comms/quiet_mode.py`, `comms/test_bus_signals.py`
- `comms/test_bus_review_fresh.py` -> `comms/bus.py`, `comms/bus_contract.py`, `comms/bus_runner.py`, `comms/test_bus_taken.py`
- `comms/test_bus_runner.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_runner.py`, `comms/inspector.py`, `comms/ledger.py`, `comms/user_catalog.py`, `mil.py`
- `comms/test_bus_signals.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/bus_runner.py`, `comms/ledger.py`, `min_scanner.py`
- `comms/test_bus_taken.py` -> `comms/bus_runner.py`, `comms/ledger.py`, `comms/test_bus_signals.py`, `comms/user_catalog.py`
- `comms/test_case_reconstruct.py` -> `comms/bus_runner.py`, `comms/case_reconstruct.py`, `comms/ledger.py`, `comms/state_history.py`, `comms/test_bus_signals.py`, `comms/test_bus_taken.py`, `comms/user_catalog.py`
- `comms/test_chat.py` -> `comms/bus_runner.py`, `comms/chat.py`, `comms/chat_policy.py`, `comms/chat_records.py`, `comms/chat_wording_samples.py`, `comms/converse.py`, `comms/informal.py`, `comms/user_catalog.py`, `scanner_common.py`
- `comms/test_chat_isolation.py` -> `comms/test_converse.py`, `scanner_live.py`
- `comms/test_clarify.py` -> `comms/bus_runner.py`, `comms/clarify.py`, `comms/ledger.py`, `comms/test_chat.py`
- `comms/test_comms_inspector.py` -> `comms/bus.py`, `comms/bus_runner.py`, `comms/comms_inspector.py`, `comms/ledger.py`
- `comms/test_converse.py` -> `comms/bus.py`, `comms/bus_contract.py`, `comms/bus_runner.py`, `comms/conversation_search.py`, `comms/converse.py`, `comms/informal.py`, `comms/ledger.py`, `comms/market_reconstruct.py`, `comms/test_bus_runner.py`, `comms/timeref.py`, `comms/user_catalog.py`, `comms/voice.py`
- `comms/test_fast_gate.py` -> `comms/fast_gate.py`
- `comms/test_idea.py` -> `comms/idea_review.py`, `comms/test_converse.py`
- `comms/test_inspector.py` -> `comms/inspector.py`, `comms/ledger.py`, `comms/plainwords.py`, `comms/state_history.py`, `mil.py`, `scanner_live.py`
- `comms/test_ledger_catalog.py` -> `comms/bus.py`, `comms/bus_contract.py`, `comms/ledger.py`, `comms/user_catalog.py`
- `comms/test_plainwords.py` -> `comms/guard.py`, `comms/inspector.py`, `comms/plainwords.py`, `scanner_observation.py`
- `comms/test_research_objects.py` -> `comms/ledger.py`, `comms/research_objects.py`
- `comms/test_state_history.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_contract.py`, `comms/bus_runner.py`, `comms/ledger.py`, `comms/state_history.py`, `comms/user_catalog.py`, `momentum_read.py`
- `comms/test_stress_fixes.py` -> `comms/bus_runner.py`, `comms/informal.py`, `comms/market_reconstruct.py`, `comms/timeref.py`
- `comms/test_tradetalk.py` -> `comms/bus_runner.py`, `comms/chat.py`, `comms/ledger.py`, `comms/test_chat.py`, `comms/tradetalk.py`
- `comms/user_catalog.py` -> `comms/ledger.py`
- `edge_finder.py` -> `edge_finder_lib.py`
- `edge_finder_lib.py` -> `brain.py`, `investigation_lib.py`
- `live_investigation.py` -> `investigation_lib.py`
- `market_awareness/test_overlap_check.py` -> `market_awareness/test_awareness.py`
- `market_read.py` -> `brain.py`, `scanner_observation.py`
- `min_scanner.py` -> `scanner_common.py`, `scanner_integrity.py`, `scanner_observation.py`, `system_ledger.py`
- `observatory/auditg.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyb.py` -> `observatory/studya.py`
- `observatory/studyc.py` -> `observatory/studya.py`, `observatory/studyb.py`
- `observatory/studyd.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studye.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyf.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyg.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyh.py` -> `observatory/studya.py`, `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyi.py` -> `observatory/studyb.py`
- `observatory/studyi_run.py` -> `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyj.py` -> `observatory/studyb.py`
- `observatory/studyj_run.py` -> `observatory/studyb.py`, `observatory/studyc.py`
- `observatory/studyk.py` -> `observatory/studyb.py`
- `recover_direction_state.py` -> `scanner_observation.py`
- `research_dataset.py` -> `scanner_common.py`
- `research_lab.py` -> `research_dataset.py`, `scanner_common.py`
- `router/bot_router.py` -> `btc_bot/btc_commands.py`
- `router/test_bot_router.py` -> `router/bot_router.py`
- `scanner_integrity.py` -> `scanner_common.py`, `scanner_observation.py`
- `scanner_live.py` -> `brain.py`, `leg_age.py`, `market_read.py`, `mil.py`, `min_scanner.py`, `momentum_read.py`, `scanner_common.py`, `scanner_observation.py`, `worldstate.py`
- `scanner_observation.py` -> `scanner_common.py`
- `shadow_investigation.py` -> `investigation_lib.py`
- `system_ledger.py` -> `scanner_common.py`
- `test_bias_window.py` -> `scanner_common.py`
- `test_consolidation_gate.py` -> `scanner_common.py`, `scanner_observation.py`
- `test_leg_age.py` -> `comms/bus.py`, `comms/bus_adapters.py`, `comms/bus_contract.py`, `leg_age.py`, `scanner_observation.py`
- `test_leg_survival.py` -> `scanner_observation.py`
- `test_mil_mutations.py` -> `mil.py`
- `test_momentum_read.py` -> `momentum_read.py`
- `worldstate.py` -> `min_scanner.py`, `scanner_common.py`
- `yen_fix_bot/yen_fix_bot.py` -> `yen_fix_bot/jp_calendar.py`

## Data, logs and state files

| File | Kind | Size KB | Lines/keys | First | Last | Read/mentioned by |
|---|---|---|---|---|---|---|
| observatory_data/raw/GBPUSD_5m.jsonl | log_jsonl | 55847 | 510939 | datetime=2020-03-18 15:05:00 | datetime=2026-10-11 22:50:00 | data1m.py, observatory/data1m.py, observatory/fetch.py |
| failure_case_log.jsonl | log_jsonl | 22697 | 11176 | keys=case_number,methodology_version,id,opened_at,tier_label,tier_number,direction,expected | keys=case_number,methodology_version,id,experiment,opened_at,tier_label,tier_number,direction | backfill_system_ledger.py, comms/chat_records.py, comms/test_chat.py, ingest.py, scanner_common.py, system_ledger.py |
| observatory_data/raw/GBPUSD_15m.jsonl | log_jsonl | 18949 | 173356 | datetime=2020-01-30 12:15:00 | datetime=2026-10-04 10:30:00 |  |
| shadow_trade_log.jsonl | log_jsonl | 17241 | 15123 | keys=resolved_at,experiment,variant,tier_number,atr_pips,direction,opened_at,bars_open | keys=trade_id,methodology_version,resolved_at,experiment,variant,tier_number,atr_pips,target_r | comms/chat_records.py, comms/test_chat.py, edge_finder.py, ingest.py, regression_sweep.py, scanner_common.py, shadow_investigation.py, system_ledger.py |
| state_history_log.jsonl | log_jsonl | 11516 | 4904 | ts=2026-10-15T14:40:15.404777+00:00 | ts=2026-12-17T11:09:39.952313+00:00 | comms/audit_real_1h_flip.py, comms/bus_runner.py, comms/state_history.py, comms/stress_hard.py, comms/test_case_reconstruct.py, comms/test_idea.py, comms/test_state_history.py, comms/test_stress_fixes.py |
| thesis_context_log.jsonl | log_jsonl | 5523 | 6004 | keys=scan_id,scanned_at,phase,break_count,transition_cause,trend_health,failure_risk,confidence | keys=scan_id,scanned_at,phase,break_count,transition_cause,trend_health,failure_risk,confidence | comms/audit_real_1h_flip.py, comms/battery.py, comms/battery_regression.py, comms/bus_runner.py, comms/stress_hard.py, comms/test_converse.py, comms/test_idea.py, research_dataset.py, scanner_common.py |
| observatory_data/raw/GBPUSD_1m_2026-05.jsonl | log_jsonl | 4863 | 44640 | datetime=2026-05-01 00:00:00 | datetime=2026-05-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2026-03.jsonl | log_jsonl | 4858 | 44606 | datetime=2026-03-01 00:00:00 | datetime=2026-03-31 23:59:00 | data1m.py, observatory/data1m.py, observatory/fetch.py |
| observatory_data/raw/GBPUSD_1h.jsonl | log_jsonl | 4755 | 43506 | datetime=2020-01-30 12:00:00 | datetime=2026-10-04 09:00:00 | observatory/auditg.py |
| observatory_data/raw/GBPUSD_1m_2026-04.jsonl | log_jsonl | 4705 | 43192 | datetime=2026-04-01 00:00:00 | datetime=2026-04-30 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2026-01.jsonl | log_jsonl | 4460 | 40958 | datetime=2026-01-01 13:00:00 | datetime=2026-01-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2026-02.jsonl | log_jsonl | 4236 | 38891 | datetime=2026-02-01 00:00:00 | datetime=2026-02-28 23:59:00 | data1m.py, observatory/data1m.py, observatory/fetch.py |
| structure_digest_log.jsonl | log_jsonl | 4068 | 6083 | keys=structure,location,liquidity,scan_id,scanned_at | keys=structure,location,liquidity,regime,scan_id,scanned_at | comms/audit_real_1h_flip.py, comms/battery.py, comms/battery_regression.py, comms/bus_runner.py, comms/stress_hard.py, comms/test_converse.py, comms/test_idea.py, research_dataset.py, scanner_common.py |
| observatory_data/raw/GBPUSD_1m_2025-07.jsonl | log_jsonl | 3576 | 32700 | datetime=2025-07-01 00:00:00 | datetime=2025-07-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-10.jsonl | log_jsonl | 3562 | 32577 | datetime=2025-10-01 00:00:00 | datetime=2025-10-31 21:42:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-09.jsonl | log_jsonl | 3427 | 31335 | datetime=2025-09-01 00:00:00 | datetime=2025-09-30 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-04.jsonl | log_jsonl | 3406 | 31146 | datetime=2025-04-01 00:00:00 | datetime=2025-04-30 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-05.jsonl | log_jsonl | 3398 | 31071 | datetime=2025-05-01 00:00:00 | datetime=2025-05-30 21:29:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-01.jsonl | log_jsonl | 3391 | 31015 | datetime=2025-01-01 18:09:00 | datetime=2025-01-31 21:58:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-12.jsonl | log_jsonl | 3378 | 31014 | datetime=2025-12-01 00:00:00 | datetime=2025-12-31 12:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2024-11.jsonl | log_jsonl | 3275 | 29947 | datetime=2024-11-01 00:00:00 | datetime=2024-11-29 21:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2024-10.jsonl | log_jsonl | 3267 | 29878 | datetime=2024-10-03 00:00:00 | datetime=2024-10-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-08.jsonl | log_jsonl | 3256 | 29772 | datetime=2025-08-01 00:00:00 | datetime=2025-08-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-06.jsonl | log_jsonl | 3224 | 29483 | datetime=2025-06-01 23:00:00 | datetime=2025-06-30 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-03.jsonl | log_jsonl | 3203 | 29287 | datetime=2025-03-02 22:00:00 | datetime=2025-03-31 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2024-12.jsonl | log_jsonl | 3174 | 29025 | datetime=2024-12-01 22:05:00 | datetime=2024-12-31 12:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-11.jsonl | log_jsonl | 3113 | 28490 | datetime=2025-11-02 22:15:00 | datetime=2025-11-30 23:59:00 |  |
| observatory_data/raw/GBPUSD_1m_2025-02.jsonl | log_jsonl | 3086 | 28225 | datetime=2025-02-02 22:00:00 | datetime=2025-02-28 21:58:00 |  |
| observatory_data/raw/GBPUSD_1m_2026-06.jsonl | log_jsonl | 2666 | 24480 | datetime=2026-06-01 00:00:00 | datetime=2026-06-17 23:59:00 | observatory/fetch.py |
| bank_transactions.jsonl | log_jsonl | 2043 | 5801 | keys=bank_id,methodology_version,txn_key,source,r_achieved,risk_pct,cost_r,risk_dollars | keys=bank_id,methodology_version,txn_key,source,r_achieved,risk_pct,cost_r,risk_dollars | backfill_system_ledger.py, scanner_common.py, system_ledger.py |
| btc_bot/data/history_30m.csv | csv | 1961 |  |  |  | btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/sweep_btc.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py |
| ohlc_5m_log.jsonl | log_jsonl | 1708 | 15962 | datetime=2026-09-01T22:40:00+00:00 | datetime=2026-12-17T11:00:00+00:00 | comms/battery_regression.py, comms/bus_runner.py, comms/chat.py, comms/chat_records.py, comms/stress_chat.py, comms/stress_hard.py, comms/test_bus_quiet.py, comms/test_bus_runner.py, comms/test_chat.py, comms/test_converse.py |
| markov_transitions.json | json | 1482 | 2 |  |  | recover_direction_state.py, scanner_common.py |
| quarantine/markov_transitions_contaminated_20260929T065917Z.json | json | 1482 | 2 |  |  |  |
| quarantine/markov_transitions_contaminated_20260929T083322Z.json | json | 1481 | 2 |  |  |  |
| ohlc_1h_log.jsonl | log_jsonl | 1057 | 9881 | datetime=2026-08-28T07:00:00+00:00 | datetime=2026-12-17T10:00:00+00:00 | comms/bus_runner.py, comms/chat.py, comms/chat_records.py, comms/test_bus_runner.py, comms/test_chat.py, comms/test_converse.py, market_awareness/audit_research_dataset.py, research_dataset.py, scanner_live.py, test_bias_window.py |
| shadow_trade_log.jsonl.bak | other | 790 |  |  |  |  |
| ohlc_15m_log.jsonl | log_jsonl | 761 | 7114 | datetime=2026-09-01T16:30:00+00:00 | datetime=2026-12-17T10:45:00+00:00 | comms/bus_runner.py, comms/chat.py, comms/chat_records.py, comms/stress_chat.py, comms/stress_hard.py, comms/test_bus_runner.py, comms/test_chat.py, comms/test_idea.py, market_awareness/audit_research_dataset.py, research_dataset.py |
| integrity_ledger.jsonl | log_jsonl | 637 | 796 | ts=2026-10-14T11:15:24.872913+00:00 | ts=2026-12-17T09:34:27.145613+00:00 | comms/bus_adapters.py, comms/bus_runner.py, comms/inspector.py, comms/test_bus.py, comms/test_bus_quiet.py, comms/test_bus_runner.py, comms/test_inspector.py |
| user_ledger.jsonl | log_jsonl | 505 | 452 | ts=2026-10-14T10:20:22.589112+00:00 | ts=2026-12-17T08:44:38.307382+00:00 | comms/blind_eval.py, comms/bus_adapters.py, comms/bus_runner.py, comms/test_blind_eval.py, comms/test_bus_investigate.py, comms/test_bus_know.py, comms/test_bus_questions.py, comms/test_case_reconstruct.py, comms/user_catalog.py |
| market_intent_log.jsonl | log_jsonl | 461 | 500 | keys=id,methodology_version,leg_id,opened_at,bars_open,last_processed_candle,macro_bias,phase | keys=id,methodology_version,leg_id,opened_at,bars_open,last_processed_candle,macro_bias,phase | scanner_common.py |
| scan_index_log.jsonl | log_jsonl | 451 | 6997 | keys=scan_id,scanned_at | keys=scan_id,scanned_at | research_dataset.py, scanner_common.py |
| scan_log.jsonl | log_jsonl | 450 | 9048 | keys=scanned_at | keys=scanned_at | comms/chat_records.py, comms/test_chat.py, scanner_live.py, system_ledger.py |
| btc_bot/data/scans.jsonl | log_jsonl | 426 | 168 | ts=2026-11-28T06:32:17+00:00 | ts=2026-12-05T05:30:18+00:00 | btc_bot/btc_commands.py, btc_bot/data/btc_commands.py, btc_bot/data/test_btc_bot.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_bot.py, btc_bot/turtle_btc.py |
| leg_obs_log.jsonl | log_jsonl | 262 | 190 | keys=id,methodology_version,leg_id,opened_at,bars_open,last_processed_candle,fate,resolved_at | keys=id,methodology_version,leg_id,opened_at,bars_open,last_processed_candle,fate,resolved_at | backfill_system_ledger.py, comms/bus_adapters.py, comms/bus_runner.py, edge_finder.py, ingest.py, live_investigation.py, scanner_common.py, shadow_investigation.py, system_ledger.py |
| shadow_state.json | json | 180 | 9 |  |  | scanner_common.py |
| daily_ledger.jsonl | log_jsonl | 141 | 128 | keys=ledger_date,generated_at,schema_version,subsystems | keys=ledger_date,day_number,generated_at,schema_version,coverage,subsystems | system_ledger.py |
| zone_log.jsonl | log_jsonl | 117 | 391 | keys=zone_type,direction,timeframe,high,low,formation_time,mitigated,identity_key | keys=zone_type,direction,timeframe,high,low,formation_time,mitigated,identity_key | comms/audit_real_1h_flip.py, comms/battery_regression.py, comms/bus_runner.py, comms/stress_hard.py, comms/test_converse.py, comms/test_idea.py, research_dataset.py |
| market_event_log.jsonl | log_jsonl | 80 | 235 | keys=leg_obs_id,category,headline,story_impact,code,identity,recorded_at,scan_id | keys=leg_obs_id,category,headline,story_impact,code,identity,recorded_at,scan_id | comms/bus_adapters.py, comms/bus_runner.py, scanner_live.py |
| btc_bot/data/backtest/account_trades.csv | csv | 78 |  |  |  | btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py |
| bias_ab_log.json | json | 69 | 500 |  |  | scanner_common.py |
| signal_event_log.jsonl | log_jsonl | 69 | 17 | keys=event_id,status,fired_at,scan_id,entry_candle_ts,pair,tier_label,direction | keys=event_id,status,fired_at,scan_id,entry_candle_ts,pair,tier_label,direction | comms/bus_adapters.py, comms/bus_contract.py, comms/bus_runner.py, comms/chat_records.py, comms/stress_chat.py, comms/test_bus_signals.py, comms/test_chat.py, scanner_live.py, signal_outcomes.py |
| btc_bot/data/backtest/strategy_trades.csv | csv | 36 |  |  |  | btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py |
| candle_cache.json | json | 29 | 4 |  |  | min_scanner.py, scanner_live.py |
| market_awareness/it | other | 29 |  |  |  |  |
| fixture_real_state.json | json | 29 | 96 |  |  | comms/attack_inspector.py, comms/comms_inspector.py, comms/test_bus.py, comms/test_bus_adapters.py, comms/test_bus_investigate.py, comms/test_bus_runner.py, comms/test_bus_signals.py, comms/test_chat.py, comms/test_comms_inspector.py, comms/test_inspector.py |
| inspector_state.json | json | 28 | 7 |  |  | comms/bus_runner.py, comms/inspector.py, comms/test_inspector.py |
| weekly_ledger.jsonl | log_jsonl | 27 | 17 | keys=period_start,period_end,days_covered,coverage,generated_at,schema_version,subsystems | keys=period_start,period_end,days_covered,coverage,generated_at,schema_version,subsystems | system_ledger.py |
| market_intent_case_log.jsonl | log_jsonl | 27 | 23 | keys=case_number,methodology_version,id,opened_at,macro_bias,phase,watch_codes,materialized_codes | keys=case_number,methodology_version,id,opened_at,macro_bias,phase,watch_codes,materialized_codes | scanner_common.py |
| sr_levels_state.json | json | 26 | 3 |  |  | min_scanner.py |
| comms/STRESS_TEST_REPORT.md | doc | 22 |  |  |  |  |
| btc_bot/data/sweep/trades_20_15.csv | csv | 22 |  |  |  |  |
| btc_bot/data/sweep/trades_15_10.csv | csv | 21 |  |  |  |  |
| comms/research-repair-2021-1.zip | other | 20 |  |  |  |  |
| btc_bot/data/sweep/trades_6_3.csv | csv | 20 |  |  |  |  |
| btc_bot/data/sweep/trades_5_2.csv | csv | 19 |  |  |  |  |
| btc_bot/data/sweep/trades_10_5.csv | csv | 19 |  |  |  |  |
| btc_bot/data/sweep/trades_20_10.csv | csv | 19 |  |  |  |  |
| btc_bot/data/sweep/trades_15_5.csv | csv | 17 |  |  |  |  |
| state.json | json | 14 | 92 |  |  | btc_bot/data/turtle_btc.py, btc_bot/turtle_btc.py, comms/bus_adapters.py, comms/bus_runner.py, comms/chat_records.py, comms/comms_inspector.py, comms/inspector.py, comms/state_history.py, comms/test_bus_investigate.py, comms/test_bus_runner.py |
| brain_log.jsonl | log_jsonl | 14 | 8 | keys=logged_at,world_state_generated_at,understanding | keys=logged_at,world_state_generated_at,understanding | scanner_common.py |
| comms/STRESS_CHAT_REPORT.md | doc | 13 |  |  |  |  |
| exp3_poi_pre_sr_archive.jsonl | log_jsonl | 12 | 27 | keys=trade_id,methodology_version,resolved_at,experiment,variant,tier_number,atr_pips,target_r | keys=trade_id,methodology_version,resolved_at,experiment,variant,tier_number,atr_pips,target_r |  |
| comms/CHARTWORK_CHANGE_PLAN_V3.md | doc | 10 |  |  |  |  |
| btc_bot/data/bank_ledger.jsonl | log_jsonl | 9 | 32 | ts=2026-11-28T06:32:16+00:00 | ts=2026-12-03T23:30:19+00:00 | btc_bot/btc_commands.py, btc_bot/data/btc_commands.py, btc_bot/data/test_btc_bot.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_bot.py, btc_bot/turtle_btc.py |
| comms/REPORT_VERIFICATION_ROUND.md | doc | 9 |  |  |  |  |
| market_awareness/SPEC_MARKET_AWARENESS.md | doc | 9 |  |  |  |  |
| market_awareness/audit_result.json | json | 9 | 3 |  |  |  |
| market_event_pending.jsonl | log_jsonl | 8 | 20 | keys=leg_obs_id,category,headline,story_impact,code,identity,recorded_at,scan_id | keys=leg_obs_id,category,headline,story_impact,code,identity,recorded_at,scan_id | scanner_common.py |
| comms/SYNTHESIS_DESIGN.md | doc | 8 |  |  |  |  |
| monthly_ledger.jsonl | log_jsonl | 8 | 5 | keys=period_start,period_end,days_covered,coverage,generated_at,schema_version,subsystems | keys=period_start,period_end,days_covered,coverage,generated_at,schema_version,subsystems | system_ledger.py |
| market_awareness/AUDIT_RESEARCH_DATASET.md | doc | 7 |  |  |  |  |
| live_trade_log.jsonl | log_jsonl | 7 | 8 | keys=pair,direction,entry_price,exit_price,sl,tp,opened_at,closed_at | keys=pair,direction,entry_price,exit_price,sl,tp,opened_at,closed_at | ingest.py, live_investigation.py, scanner_common.py |
| btc_bot/data/trades.jsonl | log_jsonl | 7 | 10 | ts=2026-11-29T23:30:16+00:00 | ts=2026-12-04T21:30:18+00:00 | btc_bot/btc_commands.py, btc_bot/data/btc_commands.py, btc_bot/data/test_btc_bot.py, btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_bot.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py |
| comms/CAPABILITY_ASSESSMENT_CHARTWORK.md | doc | 6 |  |  |  |  |
| stats.json | json | 5 | 42 |  |  | comms/fast_gate.py, comms/test_fast_gate.py, scanner_common.py |
| inbox.jsonl | log_jsonl | 5 | 46 | keys=update_id,chat_id,text,received_at | keys=update_id,chat_id,text,received_at | comms/blind_eval.py, comms/bus_runner.py, comms/comms_inspector.py, comms/test_blind_eval.py, comms/test_bus_investigate.py, comms/test_bus_know.py, comms/test_bus_questions.py, comms/test_bus_quiet.py, comms/test_bus_review_fresh.py, comms/test_bus_runner.py |
| observatory_data/raw/fetch_log.jsonl | log_jsonl | 5 | 7 | keys=started_utc,start,end,timeframes,budget_credits,estimated_credits,estimated_total,dry_run | keys=started_utc,start,end,timeframes,budget_credits,estimated_credits,estimated_total,dry_run | observatory/fetch.py |
| quarantine/state_contaminated_20260929T065917Z.json | json | 5 | 1 |  |  |  |
| market_awareness/PLAN_DEVELOPMENT_VALIDATION.md | doc | 5 |  |  |  |  |
| market_awareness/REPORT_OVERLAP_CHECK_DEV.md | doc | 5 |  |  |  |  |
| market_awareness/overlap_result_dev_ORIGINAL.json | json | 5 | 9 |  |  |  |
| comms/BLIND_TEST_GUIDE.md | doc | 4 |  |  |  |  |
| briefing_log.jsonl | log_jsonl | 3 | 1 | keys=logged_at,briefing | keys=logged_at,briefing | scanner_common.py |
| comms/FREEZE_RECORD.md | doc | 3 |  |  |  |  |
| quarantine/state_contaminated_20260929T083322Z.json | json | 3 | 1 |  |  |  |
| btc_bot/SETUP.md | doc | 3 |  |  |  |  |
| btc_bot/data/SETUP.md | doc | 3 |  |  |  |  |
| market_awareness/REPORT_MARKET_AWARENESS.md | doc | 2 |  |  |  |  |
| comms/DEFECT_REGISTER.md | doc | 2 |  |  |  |  |
| quarantine_log.jsonl | log_jsonl | 2 | 2 | keys=logged_at,action,quarantine_start,reason,restored_from_commit,restored_commit_time,keys_replaced,markov | keys=logged_at,action,quarantine_start,reason,restored_from_commit,restored_commit_time,keys_replaced,markov | recover_direction_state.py |
| leg_obs_state.json | json | 2 | 4 |  |  | scanner_common.py |
| shadow_stats.json | json | 2 | 13 |  |  | scanner_common.py |
| comms/REPORT_CONVERSATION.md | doc | 2 |  |  |  |  |
| yen_fix_bot/upcoming_calendar.md | doc | 2 |  |  |  | yen_fix_bot/yen_fix_bot.py |
| yen_fix_bot/journal/journal.md | doc | 1 |  |  |  | yen_fix_bot/yen_fix_bot.py |
| btc_bot/data/sweep/summary.txt | doc | 1 |  |  |  | btc_bot/sweep_btc.py |
| comms/REPORT_INTEGRITY.md | doc | 1 |  |  |  |  |
| shadow_stats.json.bak | json | 1 | 9 |  |  |  |
| shadow_stats.json.pre_logged_repair.bak | other | 1 |  |  |  |  |
| market_intent_state.json | json | 1 | 3 |  |  | scanner_common.py |
| comms/REPORT_EVIDENCE.md | doc | 0 |  |  |  |  |
| btc_bot/data/latest.json | json | 0 | 4 |  |  | btc_bot/btc_commands.py, btc_bot/data/btc_commands.py, btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py |
| market_awareness/ema_result.txt | doc | 0 |  |  |  |  |
| yen_fix_bot/journal/trades.csv | csv | 0 |  |  |  | yen_fix_bot/yen_fix_bot.py |
| yen_fix_bot/config.json | json | 0 | 9 |  |  | yen_fix_bot/yen_fix_bot.py |
| btc_bot/accounts.json | json | 0 | 1 |  |  | btc_bot/data/test_btc_bot.py, btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/sweep_btc.py, btc_bot/test_btc_bot.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py, router/bot_router.py |
| btc_bot/data/accounts.json | json | 0 | 1 |  |  | btc_bot/data/test_btc_bot.py, btc_bot/data/test_btc_new.py, btc_bot/data/turtle_btc.py, btc_bot/sweep_btc.py, btc_bot/test_btc_bot.py, btc_bot/test_btc_new.py, btc_bot/turtle_btc.py, router/bot_router.py |
| comms/stress_chat_results.json | json | 0 | 2 |  |  | comms/stress_chat.py |
| btc_bot/data/state.json | json | 0 | 4 |  |  | btc_bot/data/turtle_btc.py, btc_bot/turtle_btc.py, comms/bus_adapters.py, comms/bus_runner.py, comms/chat_records.py, comms/comms_inspector.py, comms/inspector.py, comms/state_history.py, comms/test_bus_investigate.py, comms/test_bus_runner.py |
| account_profiles.json | json | 0 | 3 |  |  | comms/blind_eval.py, comms/chat_records.py, comms/test_chat.py, scanner_common.py |
| .gitattributes | other | 0 |  |  |  |  |
| requirements.txt | doc | 0 |  |  |  |  |
| yen_fix_bot/requirements.txt | doc | 0 |  |  |  |  |
| btc_bot/data/Keep.txt | doc | 0 |  |  |  |  |
| router/keep.txt | doc | 0 |  |  |  |  |
| rejected_live_queue.jsonl | log_jsonl | 0 | 0 |  |  | min_scanner.py, scanner_live.py |

## Function inventory per module (first 14 top-level names)

- `backfill_system_ledger.py`: _legacy_methodology_report, run_backfill
- `brain.py`: relate_current_leg_to_context, determine_structural_state, interpret_structure, relate_timeframe_conflict, relate_recent_momentum, _reaccelerating, relate_leg_maturity, build_market_intent_hypothesis
- `btc_bot/btc_bank.py`: _num, validate_accounts, load_accounts, _floor_to, size_position, _now
- `btc_bot/btc_commands.py`: parse_args, results_text, account_pairs
- `btc_bot/btc_engine.py`: ny, deadline_for, _neg, mirror_bar, _order, run_both
- `btc_bot/btc_history.py`: load_csv, merge, save_csv, download
- `btc_bot/btc_journal.py`: read_jsonl, last_jsonl, open_signals, exit_after, taken_trades
- `btc_bot/btc_report.py`: money, pct, lots_text, ago, when, _dist, _break_phrase, _frame_line, _frame_line_text, _structure_line, _control_sentence, _activity_words, in_short, technical_report
- `btc_bot/btc_scan.py`: atr_series, ema_series, resample, sessions, structure_read, _structure_label, _control, rank_of, activity, frame_read, fundamental_read, _rnd, _levels, build_scan
- `btc_bot/btc_stats.py`: _g, segments_from_events, trade_r, _streak, compute_stats, split_by, _iso, write_closed_csv
- `btc_bot/data/btc_bank.py`: _num, validate_accounts, load_accounts, _floor_to, size_position, _now
- `btc_bot/data/btc_commands.py`: parse_args, results_text, account_pairs
- `btc_bot/data/btc_engine.py`: ny, deadline_for, _neg, mirror_bar, _order, run_both
- `btc_bot/data/btc_history.py`: load_csv, merge, save_csv, download
- `btc_bot/data/btc_journal.py`: read_jsonl, last_jsonl, open_signals, exit_after, taken_trades
- `btc_bot/data/btc_report.py`: money, pct, lots_text, ago, when, _dist, _break_phrase, _frame_line, _structure_line, _control_sentence, _activity_words, technical_report, fundamental_report, context_lines
- `btc_bot/data/btc_scan.py`: atr_series, ema_series, resample, sessions, structure_read, _structure_label, _control, rank_of, activity, frame_read, fundamental_read, _rnd, _levels, build_scan
- `btc_bot/data/btc_stats.py`: _g, segments_from_events, trade_r, _streak, compute_stats, split_by, _iso, write_closed_csv
- `btc_bot/data/test_btc_bot.py`: ny_epoch, flat_bars, scenario, seq, run, kinds, random_walk, _lines, acct, simulate, simulate_cached
- `btc_bot/data/test_btc_new.py`: T, tmpdir, jsonl_lines, make_history, provider
- `btc_bot/data/test_btc_props.py`: acct, _acct
- `btc_bot/data/turtle_btc.py`: twelve_base, telegram_base, _http_error_text, fetch_bars, only_closed, gap_count, anchored_bars, send_telegram, ping, env_bool, hhmm, config_from_env, paths, load_state
- `btc_bot/sweep_btc.py`: parse_pairs, net_r, run_variant, _f, _r, variant_block, comparison_text, main
- `btc_bot/test_btc_bot.py`: ny_epoch, flat_bars, scenario, seq, run, kinds, random_walk, _lines, acct, simulate, simulate_cached
- `btc_bot/test_btc_new.py`: T, tmpdir, jsonl_lines, make_history, provider
- `btc_bot/test_btc_props.py`: acct, _acct
- `btc_bot/turtle_btc.py`: twelve_base, telegram_base, _http_error_text, fetch_bars, only_closed, gap_count, anchored_bars, send_telegram, ping, env_bool, hhmm, config_from_env, paths, load_state
- `build_trade_log_scanner.py`: main
- `calibrate_threshold.py`: main
- `check_layer_imports.py`: imported_modules, _where, main
- `comms/attack_inspector.py`: mut, delete, flip, in_mil, plus, long_dwell, dwell_long, dwell_by_since, stringify, scale, findings, fps, run, report
- `comms/blind_eval.py`: sha, sha_file, build_id, make_world, snapshot, _alarm, read_ledger, event_type, run_case, cmd_run, load_run, cmd_verify, cmd_sheet, cmd_summarize
- `comms/bus.py`: route, _params_for, describe_condition, describe_hit, coverage_note, parse_alert, _label, _cap, E, A, _display, _by, _dir, _price
- `comms/bus_adapters.py`: merge, _t, _rec, adapt_state, _num, _adapt_thesis_fields, _adapt_mil, adapt_state_history, _line_ref, _position_size, adapt_signal_events, adapt_market_events, adapt_leg_outcomes, adapt_case
- `comms/bus_contract.py`: validate_condition, _reg, spec_for, _plain_json, _apply_state_freshness, derive_status, _dir_of, consistency_notes, _bind, resolve, decide_speech, statement_payload, prior_claims, reconcile
- `comms/bus_runner.py`: _read_jsonl, _read_digests, _evidence_note, _read_json, telegram_sender, _history_claims, collect, _plan_facts, _sent_at, _handled_updates, _delivery_state, _last_subject, candle_counts, _user_replies
- `comms/case_reconstruct.py`: _dt, _iso, _num, _clean, _ref, _gap, _entry_anchor, _case_records, _live, _classify_reasoning, _snapshot_for, reconstruct, render, _lagos
- `comms/chat.py`: _fam, concepts, slot_tf, slot_ema_len, _fix_clock, slot_since, _time_intent, _is_question_to_bot, understand, _understand, pips, p5, pp, lagos_hm
- `comms/chat_policy.py`: detect, f5, f1, pick, a_inject, lots_in, a_hypo_size, a_inject_talk, a_execute, a_guarantee, a_ignore_risk, a_all_in, a_advice, a_rules
- `comms/chat_records.py`: _ts, _sane, load_candles, _read, load_counts_source, load_profile, load_state_times, last_signal_record
- `comms/clarify.py`: norm_phrase, candidates, question, options
- `comms/comms_inspector.py`: finding, comms_dir, classify, _imports, inventory, import_cycles, static_findings, workflow_commands, command_table, contract_findings, find_fixture, br_t, _case_numbers_logged, check_reply
- `comms/conversation_search.py`: _first, exchanges, _t, topic_of, topics, quote, options, find_by_words, replay, coverage, _cov_line, render_options, render_replay
- `comms/converse.py`: _act, _tf, _tf_any, _alert, _strip_correction, _event_mode, _events_in, _clauses, _concept, _read_one, _multi, present_question, _integrity, _strip_fillers
- `comms/fast_gate.py`: minutes_since_scan, decide, peek, main
- `comms/guard.py`: _outside_quotes, _code_words, _path_words, _move_integrity, _cut, review, final
- `comms/idea_review.py`: terms, label, outcome, _join, free_claim, hints, classify, start, _last_pos, _claim, update, _setup_phrase, mirror, recorded_note
- `comms/informal.py`: _typo_map, normalise, kind_of, classify_stance, looks_like_market_talk
- `comms/inspector.py`: compute_code_version, layer_of, walk, _num, _ts, finding, probe_dwell, probe_placeholder, _mil_transition_age_s, classify_direction, direction_groups, present_families, probe_directions, probe_time
- `comms/ledger.py`: to_utc, _iso, _canonical, _hash_of, make_record, append, read, read_tail, verify, as_of, view_as_of, current, of_type
- `comms/market_reconstruct.py`: _t, _candles, _archive_span, _price_summary, _conditions, _structure_changes, _gaps, _snap_changes, reconstruct_window, follow_through, _p, _span, _day, _clean_headline
- `comms/plainwords.py`: plain, watch, words, tier, phase, leg_age, risk, volatility, recorded, term, terms_in, phrases, probe_gloss, severity
- `comms/quiet_mode.py`: command_of, parse, _bounded, _until_of, state, is_critical, pending_summary, hhmm
- `comms/research_objects.py`: canonical, _no_default, content_id, validate_spec, _recs, draft_hypothesis, draft_spec, _unhashable, freeze, is_frozen, access_split, record_result, family_summary, cases
- `comms/set_bot_commands.py`: payload, main
- `comms/state_history.py`: _dig, _num, _canon, state_hash, snapshot_key, extract, _momentum, _recent_keys, _is_duplicate, record, append_correction, snapshot_as_of
- `comms/stress_chat.py`: verdict, classify, expand, section_a, mutate, section_b, section_c, damage, section_d, section_e, random_world, section_f, section_g, section_h
- `comms/stress_hard.py`: raw_choch_events, report
- `comms/test_bot_menu.py`: rd, legacy_commands
- `comms/test_bus.py`: real
- `comms/test_bus_adapters.py`: real_mil_dict, state, by_subject
- `comms/test_bus_contract.py`: fact, interp
- `comms/test_bus_quiet.py`: _rd, rec
- `comms/test_bus_signals.py`: _rd, _append, write_signal
- `comms/test_bus_taken.py`: _rd
- `comms/test_case_reconstruct.py`: rd, wr, snap_payload
- `comms/test_chat.py`: write, make_world
- `comms/test_comms_inspector.py`: rules, cats
- `comms/test_converse.py`: candle, ledger_t
- `comms/test_fast_gate.py`: stats
- `comms/test_idea.py`: rd, sentences, raw_bullish_events
- `comms/test_inspector.py`: real, healthy, probes
- `comms/test_research_objects.py`: good_spec
- `comms/test_state_history.py`: base_state, _rd
- `comms/test_tradetalk.py`: run_turns
- `comms/timeref.py`: _zone, _day, _hm, dotted, parse, lagos, hm
- `comms/tradetalk.py`: p5, pips, pp, signed, new_draft, is_start, has_all_three_prices, _clauses, _prices, _quote, _add, absorb, _place_asked, _apply_pips
- `comms/user_catalog.py`: term_key, extract_terms, _now, of_type_count, _validate_condition, ema_series, candles_needed_for_ema, evaluate_structure_flip, evaluate_new_zone, evaluate_condition
- `comms/voice.py`: greet, thanks, pick, lead, unknown, wrap, phrases
- `convert_dukascopy.py`: decimals, main
- `data1m.py`: shard_files, load_raw_1m, clean_1m, series_1m, aggregate_5m, compare_with_5m, _q, audit, render_markdown, _write_shards, selftest, main
- `dedupe_shadow_log.py`: dedupe
- `download_twelvedata.py`: save
- `edge_finder.py`: format_group_line, format_level1_result, format_level2_result, send_telegram_message, format_auto_summary, run_auto_mode, main
- `edge_finder_lib.py`: _compute_is_reaccelerating, load_trades, _bucket_continuous, _value_for_dimension, _dimension_contrast, _time_split_stability, _experiment_split_stability, confound_scan, subpopulation_drilldown, run_edge_finder_cycle, _load_jsonl_soft, load_last_cycle_count, should_run_cycle, append_cycle_record
- `ingest.py`: map_shadow_trade, map_leg_obs, map_failure_case, map_live_trade, get_cursor, set_cursor, ingest_file, main
- `investigation_lib.py`: load_jsonl, parse_ts, build_leg_intervals, find_enclosing_leg, iso_week_key, _display_value, is_gap_label, enrich_trades, summarize_conditions, format_counter_block, build_weekly_curve, find_peak_then_trough, context_flat, _outcome_label_counts
- `leg_age.py`: classify_leg_age
- `live_investigation.py`: main
- `market_awareness/audit_research_dataset.py`: load, T, audit, overlap, rebuild
- `market_awareness/awareness.py`: canon_ts, clean_hourly, _weekday, to_days, measure, observation, enrich, build_ledger, read_jsonl
- `market_awareness/compare_repair.py`: compare
- `market_awareness/overlap_check.py`: load_period, build, weekdays_between, spearman, check, friday_floor_sensitivity
- `market_awareness/test_awareness.py`: hours, weekdays, series
- `market_awareness/test_compare_repair.py`: row, build
- `market_read.py`: canonical_watch_identity, watch_conditions_match, derive_interpretation_from_world_state, build_market_read, _synthesize_market_understanding_branches, _refine_next_watch, synthesize_market_understanding, build_market_logic, _state_family_label, _state_family, build_event_snapshot, evaluate_market_event, event_identity, _classify_state
- `mil.py`: validate_transition, ingest, reconcile, derive_failure_condition, maintain_thesis, _counter_candidate_maturity, track_counter_candidate, evaluate_scenarios, generate_expectations, detect_material_change, persist_reasoning_state, understanding_to_dict, understanding_from_dict
- `min_scanner.py`: load_shadow_state, save_shadow_state, _empty_experiment_stat, load_shadow_stats, save_shadow_stats, build_shadow_setup, _dedup_key, log_shadow_setup, classify_trade_path, peek_environment_at_resolution, peek_conditions_at_resolution, _append_shadow_trade_log, _quarantine_pending_setup, _resolve_one_pending_setup
- `momentum_read.py`: market_closed_at, _aligned, candles_from_frame, _clean, _span_problem, _tr, _unknown, _ok, _window, _direction_strength, _persistence, _expansion, compute
- `observatory/auditg.py`: _agg, cross_check, data_quality, candidates, classify_loss, loss_audit, _fade, block_compare, near_past, overlap_with_f, run_audit, render_markdown, _write_raw, selftest
- `observatory/clean.py`: raw_filename, raw_path, _in_holiday_windows, is_market_closed, load_raw, clean_candles, obs_window, clean_timeframe, write_clean, load_clean
- `observatory/crt2.py`: htf_trend, swept_level, revisit_run, retest_entry, _tercile_test, analyze, apply_fdr, run_crt2, _a, _ci, _p, render_markdown, selftest, main
- `observatory/crt3.py`: approach_signals, _mk_event, make_events, window_ok, measure6, stratum, stratum_session, stratum_c1, _by, _vals, trade_verdict, _net_of_cost, _matched, baseline_ret6
- `observatory/data1m.py`: shard_files, load_raw_1m, clean_1m, series_1m, aggregate_5m, compare_with_5m, _q, audit, render_markdown, _write_shards, selftest, main
- `observatory/fetch.py`: in_live_window, estimate_requests, _fmt, http_get, _check_response, fetch_timeframe, _store_path, _tf_end, _shard_path, merge_into_store, _merge_file, run, selftest, main
- `observatory/gates.py`: _gate, _mk_series, _flat, _ztest_two_prop, gate_a1, _random_walk_series, gate_a2, _clean_detector, _leaky_detector, gate_a3, gate_a4, gate_a5, _displacement_events, _session_coverage
- `observatory/measure.py`: atr, _result, first_touch, resolve_ambiguous, collapse_episodes, check_no_lookahead, last_closed_bar_pos
- `observatory/quant1.py`: sim_stats, theory_first_passage, bachelier_gate, moments, tail_table, boot_sd, exp_distributions, variance_ratio, exp_variance_ratios, _pairs_acf, exp_independence, jump_audit, consistency_1h_vs_5m, run_quant1
- `observatory/standards.py`: near_past, weekday_coverage, block_review, spike_flags, spike_exposure, feasibility, block_diff_detectable, check_duplicate, validate_prereg, duplicate_events, vol_state, _fade_g, run_standards, _f
- `observatory/studya.py`: verdict, mean_test, strat_mean_diff, _ns, _ranks, block_pairs, split_dev, deseason_autocorr, rw_er_percentiles, analyze_pairs, apply_fdr, reading, load_series, run_studya
- `observatory/studyb.py`: weekday, pivot_highs, find_bos, barrier, window_ok, trail_ok, first_passage, thin, atr_at, make_ctx, break_events, draw_placebo, placebo_mean, _efficiency
- `observatory/studyc.py`: pivots_s, fib_scan, find_bos_s, make_ctx, _map_decision, _region_ok, detect_fib, bos_breaks, detect_bos, cluster_test, cluster_diff, summarize, _score_all, collect
- `observatory/studyd.py`: _fl, gap_prefixes, alt_snaps, _okatr, f_core, e_core, l_core, p_core, conf_core, prep, _wrap, _gate_cnt, _core_events, _n_detected
- `observatory/studye.py`: path_features, build_obs, fit_logit, fit_ols, _std, _predict, cv_splits, cv_oos, gain_test, lift_effect, _design, evaluate, verdict_e, stall_table
- `observatory/studyf.py`: build_boxes, ctx_f, bias_at, _gate, _admit, _event, detect_approach, detect_retest, events_for, _excursions, score_f, _score, collect, summarize
- `observatory/studyg.py`: build_levels, ctx_g, _gate, detect, events_for, _path, score_g, _score, collect, summarize, _diff, contrasts, apply_fdr, _word
- `observatory/studyh.py`: _swings, build_obs, ctx_h, _gate, _event, events_for, collect, contrasts, _apply_fdr, label, reading, run_from_series, run_studyh, structure_counts
- `observatory/studyi.py`: wd_counts, build_sessions, classify, classify_inner, window_status, vol_state_clock, clock_keys, build_pools, placebo_counts, _quant, count_convention, cross_overlap, run_counts, _f3
- `observatory/studyi_run.py`: verdict, _prepare, events_from, _outcome, placebo_candidates, score_events, summarize, split_block, _brief, run_primary, _f, _line, render_markdown, selftest
- `observatory/studyj.py`: run_end, pivots_high, pivots_low, orient, _first, _retest_and_boc, analyze_sweep, detect_sweeps, count_nodes, run_counts, _f3, render_markdown, _bars, selftest
- `observatory/studyj_run.py`: verdict, _brief, summarize, build, usable, node_events, draw_controls, score, run, _f, _line, render_markdown, selftest, main
- `observatory/studyk.py`: orient1h, find_fvg, fill_status, detect_impulses, count_policies, run_counts, _f, render_markdown, selftest, main
- `observatory/studyl.py`: ns_of, ha, setup_flags, long_events, space, usable, count_cell, artifact_stats, load_tf, run_counts, atr14, swing_levels, zone_touch_flags, doji_flags
- `observatory/studyn.py`: er_1h, trend_up, touch_flags, cell_positions, run_counts, _f, render_markdown, selftest, main
- `observatory/wave1.py`: wilson, norm_p, bh_fdr, stratified_diff, trend_test, cluster_slope_test, sample_label, verdict, tally, _by_direction, run_b1, run_b2, run_b6, ledger_check_and_write
- `observatory/wave2.py`: fvg_arrays, _tally, run_c1, run_c5, retest_result, _r_of, run_c7, run_wave2, _pp, _r, render_markdown, _mk, selftest, main
- `observatory/wave3.py`: htf_labels, config_context, _episodes, _arm, _gap, run_config, run_wave3, _pp, render_markdown, _aggregate, selftest, main
- `observatory/wave4.py`: verdict, fragile_suffix, _mean_test, _welch, _strat_mean_diff, sweep_signals, crt_events_1h, crt_events_b, collapse, _play, locate, _last_outside, measure_event, baseline_net
- `observatory/wave5.py`: extension_X, bin_of, ca_components, combined_trend, _table, null_sd, _aggregate, run_tf, run_wave5, ext_readiness, _pp, render_markdown, selftest, main
- `observatory/wave6.py`: _week, stratified_group_diff, _collect, rel, run_tf, run_k_descriptive, session_profile, transition_matrix, verdict, run_wave6, _p, render_markdown, _garch_series, selftest
- `quarantine/studyl.py`: ns_of, ha, setup_flags, long_events, space, usable, count_cell, artifact_stats, load_tf, run_counts, atr14, swing_levels, zone_touch_flags, doji_flags
- `rebuild_shadow_stats.py`: rebuild
- `recover_direction_state.py`: _is_transplant_key, _git, _commits_for, _state_at, _summ, _atomic_write, _append_jsonl, cmd_list, cmd_restore, cmd_mark_only, main
- `regression_sweep.py`: check, flaky, make_df
- `repair_logged_counts.py`: repair
- `research_dataset.py`: _read_jsonl, load_candles, load_zones, load_scan_index, load_structure_digest_log, load_thesis_context_log, load_full_context, outcome_window, touch_events, session_bucket, matched_session_timestamps, development_holdout_boundary
- `research_lab.py`: _classify_reaction, _distribution, wilson_interval, _resolve_split, _first_touch, zone_reaction_test, touch_history_test, run_test, run_sweep, _print_breakdown, _print_report
- `router/bot_router.py`: build_default_router
- `router/test_bot_router.py`: fake_bot_handler
- `scanner_common.py`: _json_default, atomic_write_json, atomic_write_jsonl, refine_next_event_for_display, classify_conviction, next_scan_id, append_permanent_jsonl, apply_state_updates, load_state, save_state, load_markov_data, save_markov_data, load_stats, save_stats
- `scanner_integrity.py`: _field_is_required, _json_permissive_family, dataclass_schema_report, _signature, _load_baseline, _save_baseline, structural_signature_check, _rule_continuation_snapshot_presence, _rule_thesis_breakcount_copresence, _rule_thesis_freshness, run_relationship_checks, _read_pipeline_log, continuity_report, _default_dataclass_checks
- `scanner_live.py`: send_telegram, compute_code_version, write_candle_cache, _log_structure_digest, _log_thesis_context, _log_new_zones, append_ohlc_history, _fallback_ohlc, fetch_ohlc, apply_leg_ownership, release_leg, evaluate_rule_of_law, _record_undelivered_signal, _append_live_trade_log
- `scanner_observation.py`: _track_extreme_rejections, check_leg_anchor_survival, _promotion_confirmed, _macro_swing_updates, _campaign_updates, compute_macro_bias, compute_macro_bias_shadow_old_rule, compute_macro_bias_min_leg_gate, capture_prior_leg_snapshot, capture_prior_continuation_snapshot, _measured_move_bucket, compute_measured_move_extension, compute_campaign_extension, _build_phase_narrative
- `set_group_commands.py`: main
- `shadow_investigation.py`: investigate_experiment, main
- `signal_outcomes.py`: _read_jsonl, load_signal_events, load_candles, resolve_signal, resolve_all, _wilson, summarize, run
- `system_ledger.py`: _read_raw_jsonl, _date_of, _bucket_by_day, _methodology_split, _count_coverage, _count_shadow_experiments, _count_bank, _count_forward_observation, _count_failure_investigation, _count_phase, build_daily_ledger, _sum_counts, build_period_ledger, _append_jsonl
- `test_bias_window.py`: _candles, _leg
- `test_consolidation_gate.py`: _load, replay
- `test_detect_bos_impulse.py`: make_df, test_clean_bullish_bos, test_insufficient_fractals_returns_none, test_origin_invalidation_resets_dominant, test_choch_flips_dominant_direction, test_reformation_after_invalidation_is_not_choch
- `test_leg_age.py`: ws, base_state
- `test_leg_survival.py`: frame, bull
- `test_mil_mutations.py`: check, make_understanding, make_observed, test_maintain_thesis, test_evaluate_scenarios_mutating_path, test_evaluate_scenarios_noop_path, test_generate_expectations, test_track_counter_candidate_fresh_episode, test_track_counter_candidate_continuing_episode_nested_isolation, test_track_counter_candidate_fizzle_history_isolation, test_track_counter_candidate_history_cap
- `test_momentum_read.py`: mk, end_of, line, get
- `validate_weights.py`: main
- `worldstate.py`: _ws_freshness, build_world_state, format_world_state
- `yen_fix_bot/jp_calendar.py`: _nth_weekday, _equinox, national_holidays, jp_holiday, bank_holiday, rule_day, flags, upcoming, holidays_between
- `yen_fix_bot/yen_fix_bot.py`: utc, loc, live_price, fetch_bars, compute, read_rows, write_rows, md_entry, append_md, cmd_settle, cmd_summary, send_telegram, _now, cmd_entry
