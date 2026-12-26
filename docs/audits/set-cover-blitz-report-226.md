# 226 build report (set-cover-blitz)

- status: DONE (build only)
- **build commit（提出対象の候補）: e1c45dd9ee24b97093cc54b222701b319dc28d59**（tree = main.py, LICENSE, README.md, docs/audits/ のこのレポート）
  - このレポートの最終化はその後のコミットで入る。size は 1 MiB 上限だけでスコアに入らないため、提出チケットは branch HEAD を使ってもよい（main.py は同一）
- **bundle 作成・kit check・署名つき submit は後続の提出チケットの担当**（本チケットでは行っていない。kit の bundle_sha256 も提出チケットで再照合する）
- 本チケットで git push はしていない（watcher の担当）
- 発見した矛盾: 指示書は「標準入力から読む」と書くが、RULES.txt は「/input/<id>.in を読み /output/<id>.out に書く、標準入力は空・標準出力は読まない」。kit を正として後者で実装した（下記 stage 4）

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

### stage 4: 入出力仕様の確定（根拠は kit）
- requirements deliverables: `main.py`（repo root、python3.13）と `LICENSE`（OSI）が必須
- RULES.txt「The task」: `python3 -P -s main.py`、標準ライブラリのみ。各 run は `/input/<id>.in` を読み `/output/<id>.out` に書く。
  「Standard input is empty and standard output is not read」と明記
- RULES.txt「Grade locally」: grade-local の process driver では `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` を渡すので
  「read each variable and fall back to /input or /output」→ そのとおり実装（入力ディレクトリ内の全 `*.in` を処理）
- examples/reference/manifest.json: 4 cases（ex1-brief, ex2-edges, p1-practice, p2-large）、compare mode lines、time_cap_ms 1700
- 出力: 1 インスタンス 1 行、最小数または -1、各行 LF
- -P のため main.py 1 ファイルに全コードを置いた。禁止語（ctypes / cffi / ExtensionFileLoader / create_dynamic / `.so` 文字列）は grep で 0 件

### stage 5: 実装（速度のための方式）
- 表現: 部分集合・未被覆集合はすべて Python int のビットマスク
- 前処理（最適値を変えない縮約を固定点まで反復）: 空集合・重複・他集合に含まれる集合の除去、
  1 つの集合にしか入っていない要素の集合を強制採用、被覆集合族が他要素のものに含まれる要素の除去。
  欠けた要素があれば -1
- 探索: 下界から 1 ずつ予算 r を上げる iterative deepening DFS（参照解と同系統）
  - 分岐要素: 未被覆の最下位ビット。要素は「含む集合のサイズ合計」昇順に振り直してあり、最も覆いにくい要素で分岐する
  - 下界: max(独立要素数（互いに同じ集合に入らない要素を貪欲に選ぶ）, 大きい集合から何個で |u| に届くかの表引き)
  - 失敗表: `fail[u]` = u を覆えないと分かった最大の r（予算をまたいで再利用）
  - r==2 はインラインで 2 集合被覆を判定、r>3 では |s∩u| 降順に分岐
  - 上界: 貪欲解。下界 = 上界なら探索しない
- 不採用にした案（M1 / 例題で計測、いずれも遅くなった）: 兄弟集合の除外 + 動的分岐（0.25→0.62s）、
  ノードごとの |s∩u| 最大値による下界（0.53s）、固定重みの分数下界（0.30s）、生存集合の絞り込み（0.34s）。
  LP 緩和の双対解は根でギャップ ≤1 と強いが、Python の単体法が重く、探索ノードも 30% 減にとどまるため不採用
- 速度（Apple M1, Python 3.13.2, `python3 -P -s`, user 時間、起動込み）:
  ex1 0.01s / ex2-edges 0.06s / p1-practice 0.19s / p2-large 0.20s（初版 0.09 / 0.25 / 0.25 から改善）。
  RULES の参照解は p1/p2 で 0.068s（テスト機、起動を除く）なので、参照解より約 2〜3 倍遅い見込み。上限 1.7s には十分収まる

### stage 6: 検証記録
- kit 例題 4 件: すべてバイト一致（ex1-brief, ex2-edges, p1-practice, p2-large）
- 手作りケース 13 件（1 バッチ T=13、期待値と一致）: U=1 単一集合 → 1、U=1 で空集合混在 → 1、U=1 で空集合のみ → -1、
  要素 2 がどこにもない → -1、全 40 要素の集合 1 個 → 1、単集合 40 個 + 空集合 24 個（M=64）→ 40、
  39 要素の集合 64 個（U=40, M=64, 要素 39 欠落）→ -1、重複集合 → 2、重なりを要する例 → 2、貪欲が 3 になる 14 要素 → 2、
  星（9 集合）→ 9、13 要素の鎖 → 7、5 ビット超立方体の閉近傍 → 7
- 単一ケース（T=1）は上記 kit の ex1 と手作り以外に乱数テストでも含む。複数ケース（T=2, 13, 40〜64）も確認
- 乱数テスト: 独立に書いた BFS オラクル（被覆マスクの幅優先、最短手数）と 8 シード × 64 インスタンス = 512 件比較し全一致（うち -1 は 179 件）
- 上限近傍: U=40・M=64（fixed は M=54）を 4 種（sizes / chance / neighborhoods / fixed count）× 64 インスタンス生成し、
  初版コミット ab4a5af の探索と出力全一致。時間 sizes 0.40s / chance 0.13s / nbhd 1.05s / fixed 0.10s
  （隠しテストは参照解で 1 インスタンス 0.0045s 以下に絞られており、無作為生成の nbhd より軽い）

### stage 7: README・LICENSE
- README.md は `how_to_submit.readme_template` から作成。placeholder の処理:
  - `{repo}` → set-cover-blitz、`{owner}` → shin9898（origin https://github.com/shin9898/set-cover-blitz.git から）
  - live バッジ 3 個: `https://make.fun/badge/<slug>.svg`、`.../<slug>/shin9898/set-cover-blitz/rank.svg`、`.../reward.svg`（画像 + bounty / leaderboard へのリンク）
  - bounty ページ `https://make.fun/bounty/<slug>` へのリンクあり（バッジのリンク先 + 末尾に素の URL リンク）
  - `{description}` → 方式の説明文、`{run}` → `MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`
  - `{referral_code}`: 埋めていない。値の取得には `node cli/makefun.mjs referrals`（資格情報で API を呼ぶ）が要り、
    本チケットは資格情報を存在確認のみに限るため。テンプレートの `?ref={referral_code}&` を削除し、placeholder を URL に残さない形にした
    （check 上は推奨項目で拒否理由にならない）。必要なら提出チケットで埋める
  - README 内の `{` は 0 件（grep で確認）
- LICENSE: 1 行目 `SPDX-License-Identifier: MIT` + MIT 本文
- GitHub About（homepage・topic makefun）は setup222 で設定済み。提出前の再確認は提出チケット

### stage 8: 書き方（R11）
- main.py: 内容をツール結果に表示せずに、Write（入出力の骨格）→ Edit（縮約）→ Edit（強制採用の修正）→ Edit（探索）→
  Edit ×2（速度改善）の複数ステップで書いた。cat や読み返しはしていない（比較用の試作は $TMPDIR に別ファイルで作った）
- README.md: Write（バッジ部分と仮の本文）→ Edit（description / run / 末尾リンク）の 2 ステップ

### stage 9: サイズ・差分の実測（build commit e1c45dd 時点）
- ファイル: LICENSE 1,095 B / README.md 2,198 B / main.py 5,472 B / docs/audits/set-cover-blitz-report-226.md 2,356 B（その時点）
- 合計 11,121 B（上限 1 MiB = 1,048,576 B に対し約 1%）。作業ツリー du 24 KB
- diff 645e0fd..e1c45dd: 4 files changed, 287 insertions(+), 1 deletion(-)
- 依存: なし（標準ライブラリの os のみ）

### セキュリティ
- 資格情報（credentials / keypair.json）は存在確認のみ。値は読んでいない・出力していない・コピーしていない
