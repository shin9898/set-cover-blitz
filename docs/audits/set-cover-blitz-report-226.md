# 226 build report (set-cover-blitz)

- status: IN PROGRESS
- bundle / kit check / submit = 後続の提出チケットの担当（本チケットでは行わない）

## stage log

### stage 0: report created (commit 04fbfd4)

### stage 1: 環境・資格情報（2026-12-26 03:15Z）
- ~/claude-queue/.makefun/credentials: 存在のみ確認（中身は開いていない）
- `/usr/local/bin/gh auth status`: github.com account shin9898（active）
- Mac の python3: 3.13.2。kit の実行環境は Python 3.13（`python3 -P -s main.py`）で一致

### stage 2: requirements / kit 照合（2026-12-26 03:15Z 取得）
- requirements (`/api/competitions/<slug>/requirements`): HTTP 200、status open、harness program/v1、entry_fee null、
  entries_close 2026-12-28T16:00:00.000Z、payout total 2.01 USD（1位 1.00 / 2位 0.60 / 3位 0.41）
- kit (`https://make.fun/c/<slug>/kit`): HTTP 200、9,332,654 bytes
  - kit tarball sha256 a2be95c2ae3747b0264000645a77dc49f1553fd13e675ce9f0e0e4878f2c2dac（= header x-kit-tarball-sha256）
  - **kit.json bundle_sha256 c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817**
  - **サイト側 escrow.hashes.rules_sha256 c2ace0c4e5333d1bb270e6fbc7a5eb41ff7201ceb83959f55d0defdfc1496817 → 一致（MATCH）**
  - kit.json: competition = slug、phase dev
- 受付中・締切前・entry_fee null のため続行

### stage 3: README 要否と size model
- `how_to_submit.readme_template` は null ではない（live バッジ 3 個 + bounty リンク + `{repo}` `{owner}` `{description}` `{run}` `{referral_code}`）
- check「README with make.fun badges」は applies=true: README に `<origin>/badge/<slug>.svg` と
  `<origin>/badge/<slug>/<owner>/<repo>/rank.svg`・`reward.svg` を画像で載せ、make.fun へのリンクを持ち、
  バッジ・リンク URL に placeholder を残さないことが必須。静的バッジ（img.shields.io）は不可
  → README は必要。build 時点でテンプレートどおりに作る
- size model: program/v1 Fastest は `max_entry_bytes` 1 MiB（全ファイル合計）の上限だけ。
  サイズはスコアに入らない（順位は CPU 時間）。よって README・LICENSE・本レポートを同梱しても問題ない
- source_only: true。`ctypes` / `cffi` / `.so` 文字列などは禁止語（main.py で使わない）
