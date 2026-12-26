# set-cover-blitz 署名つき提出（228、226 の後続）

- slug: `u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`
- 報酬 $2.01、締切 2026-12-29 01:00 JST（`deadlines.entries_close` = `2026-12-28T16:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/228`、ブランチ `maint/set-cover-blitz-submit-228`
- 作業ファイル（リポジトリ外・mode 700）: `~/claude-queue/artifacts/set-cover-blitz-228/`

## 結論: submit 0 回で停止した（提出対象の tree が指示書の前提と食い違う）

環境ゲートとキー有効性ゲートは通過した。しかし提出対象 `e1c45dd9ee24b97093cc54b222701b319dc28d59` の tree は **4 ファイル**で、指示書の前提「main.py と LICENSE と README.md の 3 ファイル」と合わなかった。226 の作業途中レポート `docs/audits/set-cover-blitz-report-226.md` が tree に入っている。

受け入れ基準 1 と非機能要件「サイズ」は、この 3 ファイルの tree を厳守することを求めている。一方で、ブランチ HEAD や別のコミットで代替することは禁じられている。コード変更もできないため、本チケットの範囲では条件を満たす提出対象を用意できない。そのため、bundle・kit check・submit は行わずに止めた。**submit は 0 回**で、この版への提出はまだ無い。

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: Cursor 同梱 v24.22.1（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（shin9898 でログイン済み、credentials あり） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | origin に存在する。ただし **tree は 4 ファイル → 停止**（§4） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致（§5。停止前に取得済み） |
| 5. GitHub About | 読み戻し OK（設定変更なし、§6） |
| 6. bundle | **未実施**（停止のため） |
| 7. kit check | **未実施**（停止のため） |
| 8. submit | **0 回** |

## 1. 環境ゲート（受け入れ基準 2）

判定時刻 2026-12-26T04:09:42Z。Node のインストールとバージョン変更はしていない。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | なし |
| `/opt/homebrew/opt/node*`、`/opt/homebrew/bin/node` | なし |
| `/usr/local/opt/node*` | なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格・未使用） |

CLI の通信は `NODE_USE_ENV_PROXY=1 <Cursor の node v24.22.1> cli/makefun.mjs …` で実行した。requirements と kit の取得には `curl` を使った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを確認した。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-26T04:09:59Z
- 判定方法: 本バウンティ向けに再取得した kit（§5）の CLI（`cli/makefun.mjs` sha256 `76191066f75119be9a8a37bf9ebadda52f7df4f121aa4253537e7a57d1186a8c`）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を渡し、保存済み credentials は CLI 自身に読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が必要な quota 情報が返った
  - `entries made 0 (kept: 0)`、`left today 5 of 5`、`can submit now yes`
  - 「この版への提出はまだ無い」という前提と一致した

## 4. 提出対象（受け入れ基準 1）— ここで停止

- `git ls-remote origin`:
  - `refs/heads/maint/set-cover-blitz-build-226` → `48e732f4b2e7163e2c9bcbd291e0dc967ea8a336`（226 のレポート最終化コミット。提出対象にしない）
  - `refs/pull/1/head` も同じ値
- 提出対象の完全な SHA: **`e1c45dd9ee24b97093cc54b222701b319dc28d59`**（`build: README from readme_template (live badges, bounty link)`）
  - `git branch -r --contains` → `origin/maint/set-cover-blitz-build-226`
  - `git merge-base --is-ancestor` で origin の先端の祖先であることを確認した
  - GitHub API `repos/shin9898/set-cover-blitz/commits/<sha>` も同じ SHA を返した（origin に存在する）
- 提出 tree（`git ls-tree -r -l e1c45dd`）: **4 files**

| path | bytes | blob |
|---|---|---|
| `LICENSE` | 1095 | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` |
| `README.md` | 2198 | `a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3` |
| `docs/audits/set-cover-blitz-report-226.md` | 2356 | `9c1840b3a6295523308ce0ae8841d245d85b1394` |
| `main.py` | 5472 | `187a9e7525523bfefb77d79a855a1d5d752e8d2d` |

- サイズ実測: `git archive e1c45dd | gzip -9 | wc -c` → **4850 B**（4 ファイル込み）

### 食い違いの原因（226 ブランチの履歴）

```
04fbfd4 docs: start 226 build report                       A docs/audits/set-cover-blitz-report-226.md
4c42a73 docs: 226 report stages 1-3                        M docs/audits/set-cover-blitz-report-226.md
ab4a5af build: main.py exact set cover ... + MIT LICENSE   A LICENSE, A main.py
e0589b8 build: faster search ...                           M main.py
e1c45dd build: README from readme_template                 M README.md   ← 提出対象
48e732f docs: final 226 build report                       M docs/audits/set-cover-blitz-report-226.md
```

226 ではレポートを構築コミットより**前**に作ってコミットしている。そのため、それ以降のどの構築コミットの tree にも途中版のレポート（stage 1〜3 までの版、2356 B）が入る。225 の前例（221）では提出 tree にレポートが入っていなかった。今回も同じだろうという前提で指示書の「3 ファイル」が書かれたと思われるが、実際の tree とは違う。

### 止めた理由

- 受け入れ基準 1 は「提出 tree が main.py と LICENSE と README.md の 3 ファイルだけであること」、非機能要件は「e1c45dd の tree（3 ファイルのみ）を厳守」と求めている。e1c45dd ではどちらも満たせない
- 指示書は、ブランチ HEAD・レポートコミット 48e732f での代替と、ローカル専用コミットの参照を禁じている。新しいコミットを作ることはコード変更にあたり、範囲外である。push もできない
- 「完了条件を満たせない場合は無理に進めない」「別経路で回避しない」に従い、bundle・kit check・submit の前で止めた

### 統括の判断が要る点（締切 2026-12-28T16:00:00Z までに）

1. **4 ファイルの tree のまま提出してよいと認める**: e1c45dd のまま後続チケットで提出する。追加の `docs/audits/…226.md` は Markdown の途中レポート（stage 0〜3）で、中身は環境確認・kit 照合・README 要否の記録である。目視の範囲では資格情報の値は含まない。kit check の `entry_source` や `snapshot` で問題になるかどうかは未確認（check を実行していないため）。なお、この途中レポート自身の stage 3 には「size model: program/v1 Fastest は `max_entry_bytes` 1 MiB（全ファイル合計）の上限だけ。サイズはスコアに入らない（順位は CPU 時間）。よって README・LICENSE・本レポートを同梱しても問題ない」とある。226 は同梱を意図して判断していた
2. **3 ファイルの tree を作り直す**: 構築チケット側で、レポートを含まない tree の構築コミットを作って push する（例: ブランチ上で `git rm` したコミット、またはレポートを別ブランチに分けた構築）。その後、新しい SHA で提出チケットを再投入する。main.py・LICENSE・README.md の blob は上の表と同じものになる想定

## 5. requirements と kit（受け入れ基準 3、停止前に取得済み）

- 取得時刻: 2026-12-26T04:09:49Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0）
  - `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,332,654 bytes
  - kit.tgz sha256 `a2be95c2ae3747b0264000645a77dc49f1553fd13e675ce9f0e0e4878f2c2dac`（ヘッダー `x-kit-tarball-sha256` と一致。226 と同じ）

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817` |

**3 者一致**（226 の記録 `c2ace0c4…6817` とも同じ）。

## 6. GitHub About（受け入れ基準 3、設定変更なし）

- 読み戻し（2026-12-26T04:10:10Z、`/usr/local/bin/gh repo view shin9898/set-cover-blitz --json homepageUrl,repositoryTopics,visibility,description`）:
  - `homepageUrl` = `https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`
  - `repositoryTopics` = `[makefun]`
  - `visibility` = `PUBLIC`
  - `description` = `make.fun Set Cover Blitz: Minimum Subsets in Least CPU`
- 期待どおり（bounty ページへのリンクと topic `makefun`）

## 7. bundle・kit check・submit（受け入れ基準 4・5）

§4 で止めたため、いずれも実行していない。repo_readme・thinking_revised・thinking_reproduces の check 結果、submission id、repo_owner・account_wallet のサイト判定は、まだ無い。

再開するときのレシピ（正典 R11、225 と同じ形）:

- `--session`: 226 の構築セッション（`~/.claude/projects/-Users-apple-claude-queue-worktrees-226/` 配下の、実装担当の jsonl）
- `--prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other`
- `--prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session"`
- `--redact-file ~/claude-queue/assets/makefun/redact.txt`。先に `--dry-run` で確認する
- submit は `--keypair ~/claude-queue/.makefun/keypair.json`（パスだけを渡す）

## 8. 指示書との食い違い

1. **提出 tree のファイル数**: 指示書は「e1c45dd の tree は main.py と LICENSE と README.md の 3 ファイル（226 の実装記録で確認済み）」としている。実際は `docs/audits/set-cover-blitz-report-226.md` を含む 4 ファイルだった（§4）。本チケットはこれを理由に停止した
2. kit の CLI（`76191066…`）と tarball（`a2be95c2…`）は、225・226 のときと同じだった

## 9. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。status では CLI に `HOME` だけを渡し、値は CLI 自身が読んだ。本レポートには API キー・鍵の値、redact.txt の中身を含めていない。64 桁の hex は sha256、40 桁の hex はコミット SHA と blob である。
