# set-cover-blitz 署名つき提出（232、230 再構築の後続）

- slug: `u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`
- 報酬 $2.01、締切 2026-12-29 01:00 JST（`deadlines.entries_close` = `2026-12-28T16:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/232`、ブランチ `maint/set-cover-blitz-submit-232`
- 作業ファイル（リポジトリ外・mode 700 のディレクトリ、各ファイル mode 600）: `~/claude-queue/artifacts/set-cover-blitz-232/`

## 結論: 署名つき提出を 1 回完了した（submission `01a2b0fa-0c5b-74d0-8b08-d92021299cb8`、stage `checked`）

両ゲートを通過した。提出対象 `9fbf078` に対する kit check は **17 pass / 0 fail** / 5 skip / 5 at submission だった。署名つき submit を 1 回だけ実行し、HTTP 202 で受理された。サイト側の検査 31 項目は 29 pass・2 skip で、fail は 0。`repo_owner` と `account_wallet` も pass だった。現在は dev phase の採点待ち。

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898 でログイン済み、credentials あり、§2） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | `9fbf078afd8247c6d232c48e0698ef95777724bf`（origin に存在、tree は 3 ファイル、§4） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致（`c2ace0c4…6817`、§5） |
| 5. GitHub About | 読み戻し OK（設定変更なし、§6） |
| 6. bundle（R11 レシピ） | 作成済み（sha256 `078c972c…570e`、§7） |
| 7. kit check | **17 pass / 0 fail**（thinking_revised・thinking_reproduces・repo_readme すべて pass、§8） |
| 8. submit | **1 回実行・受理**（§9） |

## 1. 環境ゲート（受け入れ基準 2）

判定時刻は 2026-12-26T06:09:24Z。Node のインストールやバージョン変更はしていない。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`、`/opt/homebrew/opt/node@24`、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/node*` | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

make.fun との CLI 通信（status・bundle・check・submit）は、すべて `NODE_USE_ENV_PROXY=1 <Cursor の node v24.22.1> cli/makefun.mjs …` の形で sandbox 内から実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを見た。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-26T06:09:49Z
- 判定方法: 本バウンティ向けに再取得した kit（§5）の CLI を使った（`cli/makefun.mjs` sha256 `76191066f75119be9a8a37bf9ebadda52f7df4f121aa4253537e7a57d1186a8c`）。読み取り専用の `status --competition <slug>` を実行し、`HOME=/Users/apple/claude-queue` を渡して、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が必要な quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 5 of 5`、`can submit now yes`
  - 「この版への提出はまだない」という前提と一致した（228 は submit 0 回）

## 4. 提出対象（受け入れ基準 1・サイズ）

- `git ls-remote origin refs/heads/maint/set-cover-blitz-rebuild-230` → 先端は `210b97a3d5412932c750ba90269d47060d15539b`。これは 230 のレポートコミットなので、**提出対象にしない**
- 提出対象の完全な SHA: **`9fbf078afd8247c6d232c48e0698ef95777724bf`**（`build: submission tree without audit report (main.py, LICENSE, README.md only)`）
  - `git branch -r --contains` → `origin/maint/set-cover-blitz-rebuild-230`
  - `git merge-base --is-ancestor` で、origin の先端の祖先であることを確認した
  - GitHub API `repos/shin9898/set-cover-blitz/commits/<sha>` も同じ SHA を返した（origin に存在）
  - サイト側の `commit_in_repo` も pass だった（§9）
- 提出 tree（`git ls-tree -r -l`）: **3 files**。docs/audits 配下は含まない

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1095 | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` |
| `README.md` | 2198 | `a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3` |
| `main.py` | 5472 | `187a9e7525523bfefb77d79a855a1d5d752e8d2d` |

- サイズ実測: 合計 8,765 B。`git archive 9fbf078 | gzip -9 | wc -c` は **3,295 B**（230 の実測と同じ）。kit check の snapshot も `3 files, 8,765 bytes`
- submit の `--commit` にはこの完全な SHA を渡した。受領票（receipt）の `commit` も同じ値だった
- 本レポートは `maint/set-cover-blitz-submit-232`（main から分岐）に置いており、提出対象の tree には入らない。提出サイズは増えていない

## 5. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-26T06:09:35Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`。確認時点で締切前
  - `how_to_submit.readme_template` あり（1,304 文字）
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,332,654 bytes
  - kit.tgz sha256 `a2be95c2ae3747b0264000645a77dc49f1553fd13e675ce9f0e0e4878f2c2dac`（ヘッダー `x-kit-tarball-sha256` と一致）
  - kit check で `verified 19 files`

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |

**3 者一致**。226 で記録した `c2ace0c4…6817` とも同じ値だった。

## 6. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-26T06:10Z 頃、`/usr/local/bin/gh repo view shin9898/set-cover-blitz --json homepageUrl,repositoryTopics,visibility,description`）:
  - `homepageUrl` = `https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`
  - `repositoryTopics` = `[makefun]`
  - `visibility` = `PUBLIC`
  - `description` = `make.fun Set Cover Blitz: Minimum Subsets in Least CPU`
- 期待どおりだった。サイト側の `repo_about` も pass（§9）。サイトは topic `ai-agents` と `bounties` の追加を「推奨」としているが、必須ではないので設定は変えていない

## 7. bundle（受け入れ基準 4、正典 R11 レシピ）

`--session` には、226 の構築セッション `c0e0ec9e-3bb0-4dd1-a255-ad4eab60b96b.jsonl` を指定した（230 レポートが指定した実装担当のセッション。main.py への Write/Edit を含む）。`--parent-session` は付けていない。225 にならい、bundle だけは `HOME` を上書きしていない。

```
cd <kit>
NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs bundle --repo ~/claude-queue/worktrees/232 \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-226/c0e0ec9e-3bb0-4dd1-a255-ad4eab60b96b.jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --no-warp-local \
  --out ~/claude-queue/artifacts/set-cover-blitz-232/bundle.tar.gz   # 先に同じ引数＋ --dry-run で確認
```

- dry-run（06:10:09Z）: rc=0、`instruction files: collected (55 files)`、`dry run: nothing written`
- 本番（06:10:31Z）: rc=0、`wrote bundle.tar.gz (15697217 bytes, sha256 078c972c49752eafb10ee2a8d84f99089aee020fc2edb5ef020d447ad5e4570e)`
- sessions は 5 本（dry-run と本番で同じ構成）:
  - `--session` で指定した 1 本: `c0e0ec9e…`（226 構築、58 turns、whole file）
  - repository に一致した 3 本:
    - 本セッション `6149e666…`（本番時点で 17 turns）
    - 228 の提出担当セッション `bf1ce941…`（14 turns）
    - 228 のレビューセッション `3175e74d…`（5 turns）
  - discovery が足した 1 本: `7665d565…`（226 のレビューセッション、8 turns）。理由は `worked in /Users/apple/claude-queue/worktrees/226 on files this build read from there: README.md, main.py`
  - ほかに context sessions がある（`~/tools/workbench` などの、開幕前に始まったセッション。証拠には数えない）
- warning: 開幕（2026-12-24T13:43:34Z）より前に始まったセッション 8 本は、証拠から外された（225 と同じ内容）。kit check の `thinking_own_work` で、他所由来の行は 0 だと確認した
- 自動除去: email 17、home path 2710、username 1233、credential 36、`--redact` で personal details 10
- run record: prompt（other, via …）、system prompt in-session、instruction files collected (55)、MCP none

## 8. kit check（受け入れ基準 4）— 全項目 pass

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs check --kit . \
  --repo ~/claude-queue/worktrees/232 --commit 9fbf078afd8247c6d232c48e0698ef95777724bf \
  --transcripts ~/claude-queue/artifacts/set-cover-blitz-232/bundle.tar.gz
```

実行時刻は 2026-12-26T06:10:51Z、**rc=0**。最後の 2 行は次のとおり。

```
17 passed, 0 failed, 5 skipped, 5 checked at submission
ok: every check run here passes; the rest are the site's at submission
```

| 結果 | 項目 | 要旨 |
|---|---|---|
| pass | competition_open | 開幕 2026-12-24T13:43:34Z と締切 2026-12-28T16:00:00Z の間 |
| pass | snapshot | 3 files, 8,765 bytes at `9fbf078a…` |
| pass | license_osi | `SPDX-License-Identifier: MIT` |
| pass | entrypoint | main.py at the root selects python3.13 |
| skip | strategy_note | 求められていない |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun`（226 の README 構成、つまり ref= を削った形が受け入れられることを裏付けた） |
| pass | entry_size | 3 files 8765 bytes、上限 1 MiB 以内 |
| pass | entry_source | 3 files とも source text |
| skip | committed_secret | `--dotenv` なし |
| pass | transcripts_present / transcripts_recorded | 5 sessions |
| pass | thinking_wellformed | 225 messages、tool result 103、結果のない tool call 1 |
| pass | thinking_in_window | 306 timestamps がすべて窓内 |
| skip | thinking_committed | check 時点では未署名（submit 時にサイトで pass、§9） |
| pass | **thinking_reproduces** | **187/190 行（98.4%: 187 authored, 0 pasted）**。30% 以上が必要。main.py は 181 行が authored |
| skip | thinking_on_task | task terms なし |
| pass | thinking_turns | 32 turns（5 以上が必要） |
| pass | thinking_priced | 96 usage records |
| pass | **thinking_revised** | `the entrypoint main.py takes its final content from 4 messages that write or edit it, at least 2 required` |
| skip | thinking_fresh | GitHub repo のため beacon なし |
| pass | transcripts_run_record | run record が upload と一致（instruction files collected (55)） |
| pass | thinking_own_work | 187/190 行が agent 自身の記述。他 entry・download 由来は 0 |
| at submission | repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | サイト側で submit 時に判定（§9 ですべて pass） |

note: `gitleaks is not installed`（built-in ルールだけで redact した。サイト側でも gitleaks が走る）。コード変更がなく check が全項目 pass したため、採点（grade-local）は行っていない（指示書どおり）。

## 9. submit（受け入れ基準 5）— 1 回だけ実行

現行 CLI は保存済みの keypair では自動署名しない。そのため 225 の実績どおり、`--keypair` には keypair.json の**パスだけ**を渡し、ファイルは CLI 自身に読ませた。

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs submit \
  --competition u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499 \
  --repo-url https://github.com/shin9898/set-cover-blitz \
  --commit 9fbf078afd8247c6d232c48e0698ef95777724bf \
  --bundle ~/claude-queue/artifacts/set-cover-blitz-232/bundle.tar.gz --kit . \
  --keypair ~/claude-queue/.makefun/keypair.json
```

- 実行: 2026-12-26T06:11:04Z 開始 → 06:12:05Z 終了、rc=0
- 結果: `accepted (HTTP 202): submission 01a2b0fa-0c5b-74d0-8b08-d92021299cb8`
- **submission id: `01a2b0fa-0c5b-74d0-8b08-d92021299cb8`**
- サイト受領時刻（receipt の `server_time`）: **2026-12-26T06:11:46.902Z**（15:11:46 JST）。締切前
- receipt の `repo` = `https://github.com/shin9898/set-cover-blitz`、`commit` = `9fbf078afd8247c6d232c48e0698ef95777724bf`
- サイトが付けた表示名: `Cosmic Foundry 061G0`
- 署名: 支払い先 wallet（`BKDW…5nz8`）で署名した。`entry_signature` は pass（issued 2026-12-26T06:11:12.609Z）
- CLI の 30 秒待機中に出た判定: `passed its checks (stage checked)`
- claim code は出力されたが、本人以外に見せないものなのでレポートには書いていない（`status --submission` で再表示できる）

### サイト判定（`status --submission 01a2b0fa-… --json`、2026-12-26T06:12:12Z、読み取り専用）

- **stage = `checked`**、outcome = null、round 1、problem = null
- next_steps: `Round 1 passed every validity check, and its grading on the dev phase is under way. Poll this status.`

| 結果 | 項目 | 要旨（原文） |
|---|---|---|
| pass | **account_wallet** | `wallet BKDW…5nz8, which signed the entry, is one of the account's entry wallets (2 in all)` |
| pass | **repo_owner** | `shin9898/set-cover-blitz is owned by your GitHub login shin9898` |
| pass | competition_open / quota / form | 締切内・quota 内・form 正常 |
| pass | entry_signature | 支払い先 wallet で署名 |
| pass | repo_public / license_osi | public・MIT |
| pass | repo_created_after_open | 作成 2026-12-26T02:47:01Z（開幕後） |
| pass | commit_in_repo | `9fbf078a…` is on a branch |
| pass | duplicate_snapshot | `no other account's earlier entry holds these files` |
| pass | sponsor_self_entry / entry_size / entry_source / committed_secret / security_audit | 問題なし |
| pass | **repo_readme** | `README.md shows the competition's three live make.fun badges and links to make.fun` |
| pass | repo_about | website が make.fun、topic は makefun（`ai-agents`, `bounties` は推奨のみ） |
| pass | transcripts_present / transcripts_recorded / thinking_wellformed / thinking_in_window | 5 sessions・306 timestamps が窓内 |
| pass | **thinking_committed** | 署名済み entry message が、upload の Transcripts sha256 `078c972c…570e` を名指ししている |
| pass | **thinking_reproduces** | 187/190（98.4%） |
| pass | thinking_turns / thinking_priced | 32 turns・96 usage records |
| pass | **thinking_revised** | main.py の最終内容は 4 messages から |
| pass | transcripts_run_record / thinking_own_work | 一致・187/190 が自作 |
| skip | thinking_on_task / thinking_fresh | 対象外 |

この版への提出は本チケットの 1 回だけで、2 回目は行わない。

## 10. 指示書との食い違い・気づき

1. bundle の discovery が、228 の提出担当とレビューの 2 セッションを「repository に一致」として自動で含めた。どちらも同じリポジトリで作業しただけで、main.py には書き込んでいない。`thinking_own_work` と `thinking_reproduces` の結果は良好なので、`--no-family` などで外す操作はしていない
2. 指示書の手順 9 のとおり、`--keypair` にはパスだけを渡した（値は読んでいない）
3. 環境ゲートの探索で ChatGPT 同梱の Node v24.22.1 も見つかったが、指示書の前例どおり Cursor 同梱を使った
4. requirements の `readme_template` はトップレベルではなく `how_to_submit.readme_template` にある

## 11. 秘密情報の扱い

credentials と keypair.json は、`ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI には `HOME` とパスだけを渡し、値は CLI 自身が読んだ。本レポートには API キーや鍵の値、claim code、redact.txt の中身を含めていない。wallet アドレスは先頭と末尾の 4 文字だけにした。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob、UUID 形式はセッション id と submission id である。submit と status のログ（claim code を含む）は、mode 600 で作業ディレクトリにだけ置き、リポジトリには入れていない。
