# set-cover-blitz 再構築レポート（230、228 の後続）

- status: DONE（再構築のみ。bundle・kit check・submit はしていない）
- slug: `u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499`、報酬 $2.01、締切 2026-12-28T16:00:00Z
- ブランチ: `maint/set-cover-blitz-rebuild-230`（git push はしていない。push は watcher の担当）

## 結論

**新しい提出対象コミット: `9fbf078afd8247c6d232c48e0698ef95777724bf`**

- tree は `main.py`・`LICENSE`・`README.md` の 3 ファイルだけ。`docs/audits/` 配下を含まない
- 3 ファイルの blob は土台 `e1c45dd9ee24b97093cc54b222701b319dc28d59` と同一
- このレポートは提出対象コミットの**後**のコミットで追加した。提出対象の tree には入っていない
- **bundle 作成・kit check・submit は後続の提出チケットの担当**。本チケットでは行っていない

## 段階記録

### 1. 資格情報（2026-12-26T05:12Z）

- `~/claude-queue/.makefun/credentials`: `test -e` で存在だけを確認した。中身は開いていない
- `/usr/local/bin/gh auth status`: `Logged in to github.com account shin9898 (keyring)`、Active account: true

### 2. requirements 再確認（2026-12-26T05:12:51Z）

`GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200

- `competition.status` = `open`
- `entry_fee` = `null`（キーあり・値 null、参加費 $0）
- `deadlines.entries_close` = `2026-12-28T16:00:00.000Z`（締切前）
- `escrow.hashes.rules_sha256` = `c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817`（226・228 と同じ）

受付中・締切前・entry_fee null のため続行した。

### 3. 土台コミット

- `e1c45dd9ee24b97093cc54b222701b319dc28d59` は `git branch -r --contains` で `origin/maint/set-cover-blitz-build-226` に含まれる（origin に存在する）
- 土台の tree（`git ls-tree -r -l e1c45dd`）:

```
100644 blob 79837bb6e247a6c3f305dae71e7caf7444bc8f1f    1095	LICENSE
100644 blob a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3    2198	README.md
100644 blob 9c1840b3a6295523308ce0ae8841d245d85b1394    2356	docs/audits/set-cover-blitz-report-226.md
100644 blob 187a9e7525523bfefb77d79a855a1d5d752e8d2d    5472	main.py
```

### 4. 新しい提出対象コミットの作成

作り方: このブランチ（`645e0fd` = main と同じ位置）を `git merge --ff-only e1c45dd` で土台まで進め、`git rm docs/audits/set-cover-blitz-report-226.md` してコミットした。履歴は土台の子になる。

```
645e0fd Initial commit
  ... 226 の構築履歴 ...
e1c45dd build: README from readme_template      ← 土台（4 ファイル）
9fbf078 build: submission tree without audit report   ← 新しい提出対象（3 ファイル）
<next>  docs: 230 rebuild report                 ← 本レポート（提出対象ではない）
```

新しい提出対象の tree（`git ls-tree -r -l 9fbf078afd8247c6d232c48e0698ef95777724bf`）:

```
100644 blob 79837bb6e247a6c3f305dae71e7caf7444bc8f1f    1095	LICENSE
100644 blob a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3    2198	README.md
100644 blob 187a9e7525523bfefb77d79a855a1d5d752e8d2d    5472	main.py
```

blob 照合（`git rev-parse <commit>:<path>`）:

| path | 土台 e1c45dd | 新 9fbf078 | 一致 |
|---|---|---|---|
| main.py | `187a9e7525523bfefb77d79a855a1d5d752e8d2d` | `187a9e7525523bfefb77d79a855a1d5d752e8d2d` | ✓ |
| LICENSE | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` | `79837bb6e247a6c3f305dae71e7caf7444bc8f1f` | ✓ |
| README.md | `a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3` | `a7c0caf2e7f8d6e4279b18adc8afd3f8b3cd0ec3` | ✓ |

`git diff --stat e1c45dd 9fbf078` → `docs/audits/set-cover-blitz-report-226.md | 33 ----`（1 file changed, 33 deletions）。

サイズ実測（提出対象 9fbf078）:

- 3 ファイル合計 8,765 B（上限 1 MiB = 1,048,576 B の約 0.8%）
- `git archive 9fbf078 | gzip -9 | wc -c` → 3,295 B（228 時点の 4 ファイル版は 4,850 B）
- `git archive --format=tar 9fbf078 | wc -c` → 20,480 B

### 5. 動作確認（新コミットの main.py）

`git archive 9fbf078 main.py | tar -x` で `$TMPDIR` に取り出して実行した（取り出した main.py の `git hash-object` は `187a9e75…2d2d` で blob と一致）。Python 3.13.2（Apple M1）、`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` を渡して `python3 -P -s main.py`。

kit 例題（228 で取得した kit、tarball sha256 `a2be95c2…2dac`）: 4 件すべてバイト一致。4 件まとめて real 0.45s。

| case | 結果 |
|---|---|
| ex1-brief | MATCH |
| ex2-edges | MATCH |
| p1-practice | MATCH |
| p2-large | MATCH |

自作ケース（226 の手作りケースから抜粋）:

| case | 内容 | 期待 | 出力 |
|---|---|---|---|
| c1-single | T=1、U=1、集合 {0} | 1 | 1 |
| c2-impossible | U=3、要素 2 がどこにもない | -1 | -1 |
| c3-u40m64-singletons | U=40・M=64、単集合 40 個 + 空集合 24 個 | 40 | 40 |
| c4-u40m64-missing39 | U=40・M=64、39 要素の集合 64 個（要素 39 欠落） | -1 | -1 |
| c5-u40m64-fullset | U=40・M=64、単集合 40 + 全体集合 1 + 空集合 23 | 1 | 1 |
| c6-batch | T=4、c1〜c4 を 1 バッチに | 1 / -1 / 40 / -1 | 1 / -1 / 40 / -1 |

すべて期待どおり。

### 6. エントリポイントの書き方（R11）

main.py・LICENSE・README.md は一切編集していない（Write/Edit も使っていない）。tree から 1 ファイルを `git rm` しただけで、blob は土台と同一（§4 の表）。main.py の内容はツール結果に表示していない（実行用には `git archive` で取り出しただけ）。

## 後続の提出チケットへ

- 提出対象: `9fbf078afd8247c6d232c48e0698ef95777724bf`（watcher の push 後に `git ls-remote` / `branch -r --contains` で origin にあることを確認すること）。ブランチ HEAD（このレポートのコミット）は提出対象ではない
- bundle の `--session`: main.py を作成した 226 構築セッション
  - `~/.claude/projects/-Users-apple-claude-queue-worktrees-226/c0e0ec9e-3bb0-4dd1-a255-ad4eab60b96b.jsonl`（1,735,586 B、610 行、最終更新 Dec 26 12:26、gitBranch `maint/set-cover-blitz-build-226`。main.py への Write/Edit 9 回を含む実装担当のセッション）
  - 同じディレクトリの `7665d565-ff55-456f-8262-a192ccd3ef01.jsonl`（79 行、Dec 26 12:38）は main.py への書き込みを含まない別セッションで、`--session` には使わない
  - 本 230 セッションは main.py を書いていない
- それ以外のレシピ（`--prompt-file` / `--prompt-via` / `--redact-file` / `--keypair`）は 228 レポート §7 のとおり

## 指示書・既存記録との食い違い

- なし（土台の tree が 4 ファイルであることは 228 の記録どおりだった）

## 秘密情報の扱い

credentials・keypair.json は存在確認のみで、値は読んでいない・出力していない・コピーしていない。本レポートの 40 桁 hex はコミット SHA と blob、64 桁 hex は sha256。
