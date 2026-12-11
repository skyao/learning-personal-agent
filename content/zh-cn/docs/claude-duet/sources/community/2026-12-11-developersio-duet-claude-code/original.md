来源：https://dev.classmethod.jp/articles/20261211-cc-updates-v2-1-345/
取文：2026-12-11，直接下载

## Claude Code v2.1.345 の主要アップデート - Claude Duet と Claude Code の連携

Claude Code v2.1.345 の主要アップデートを解説します。本日、リサーチプレビューを終えた Claude Duet から Claude Code のセッションを開始し、メッセージを送るまでを試しました。ワークフローの再開、auto mode の承認の見直し、更新前に確認したい破壊的変更もまとめています。

[Claude](/tags/claude/)[Claude Code](/tags/claude-code/)[アップデート](/tags/updates/)

[![](images/img-01-0b4845.webp)石川覚](/author/ishikawa-satoru/)

2026.12.11

クラウド事業統括本部の石川です。Claude Code の v2.1.345（2026-12-10 公開）がリリースされました。同じ日に Claude Duet がリサーチプレビューを終え、Duet から Claude Code のセッションを開始できるようになったため、今回はこちらも実際に試しました。

前回のアップデート記事はこちらです。

<https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341/>

### アップデートサマリー

v2.1.345 では 105 件の変更が入りました。内訳は追加（Added）16 件、修正（Fixed）52 件、改善（Improved）11 件、変更（Changed）26 件です。CHANGELOG で breaking と明記された変更が 6 件あり、そのうち 5 件はセルフホストランナー向けです。VS Code 拡張向けの変更が 10 件、Claude Code on the web 向けの変更が 7 件含まれます。

なお、v2.1.342〜v2.1.344 は npm・CHANGELOG ともに存在しません。また、2026-12-11 時点で v2.1.345 は npm の dist-tag `next` で公開されており、`latest` は v2.1.341 です。

### 関連トピック: Claude Duet がリサーチプレビューを終了

ここからは Claude Code の CHANGELOG には記載のない、claude.com による同日（2026-12-10）の発表です。

<https://x.com/ClaudeDevs/status/2131092474659541373>

Claude Duet がリサーチプレビューを終了しました。発表の内容は次のとおりです。

- 対象は Pro・Max・Ultra・Team プランで、iOS・Android・Mac・Web で利用できます。EEA・英国・スイスは対象外です
- Team プランでは 2026-12-17 に有効になります。オーナーはそれより早く有効にすることも、オフのままにすることもできます
- Enterprise プランはプライベートベータを申請できます
- 既定のモデルは Claude Opus 5.5 です
- Claude Duet での作業には、Claude・Claude Code と同じプランの使用量上限が適用されます

Claude Code との連携については、次の 2 点が説明されています。

- アプリから Claude Code のセッションやプロジェクトを開始でき、何を読み取り、何を操作できるかを選べる
- Claude Duet は Claude Code のセッションやプロジェクトに、毎回の許可カードなしでメッセージを送れる。各メッセージは Auto mode がチェックし、重要な依頼についてはユーザーに確認する

### 注目のアップデート

#### 新機能: /workflows で失敗・停止したワークフローを再開

`/workflows` で `p` を押すと、失敗したワークフローや停止したワークフローを再開できるようになりました。完了済みのエージェントは再実行されません。

途中で止めたり失敗したりしたワークフローも、完了済みのエージェントを再実行せずに続きから進められるため、エージェント数の多いワークフローほど待ち時間と利用量を抑えられます。

#### 新機能: VS Code 拡張にターミナルとタブを参照するツールを追加

VS Code 拡張に、最近のターミナルコマンドとその出力を Claude が参照するツールと、開いているタブを一覧するツールが追加されました。許可ルールで、それぞれ確認を求めるようにしたり無効にしたりできます。

ターミナルのエラー出力をチャットに貼り付ける手間が減る一方、出力に秘密情報が含まれることもあるため、許可ルールで確認を求める設定にするかを先に決めておくのがおすすめです。

#### 新機能: /login に Workforce Identity と Microsoft Entra ID のサインインを追加

Anthropic の Enterprise Admin Console で管理されている組織向けに、`/login` で Workforce Identity（Vertex AI）と Microsoft Entra ID（Foundry）によるサインインができるようになりました。gcloud や az によるサインインを置き換えるものです。Workforce Identity の管理者は、利用者が更新する前にリダイレクトアドレスを ID プロバイダーに登録する必要があります（後述の「破壊的変更・要対応」を参照）。

Workforce Identity でサインインする組織では、利用者の更新前に管理者が登録を済ませておかないとサインインできなくなるため、更新の順番に注意してください。

#### 不具合解消: Node.js 18・20 の npm install で古い版が入る問題を修正

Node.js 18 と 20 で `npm install` すると、6 月公開の 2.1.197 がインストールされる問題が修正されました。バージョンを固定していなければ現行版が入ります。

Node.js 18・20 の環境でバージョンを固定せずに npm でインストールしていた方は、意図せず古い版を使っていなかったか、`claude --version` で一度確認しておくと安心です。

#### セキュリティ: auto mode の承認経路を見直し

auto mode で、スキル・コマンド・エージェントのフックによる承認が無視されるようになりました。設定ファイルとプラグインのフックは引き続き承認できます。また、サンドボックス化された Bash コマンドも他のコマンドと同様にチェックされるようになり、`sandbox.autoAllowBashIfSandboxed` では承認されなくなりました（設定例は後述）。

auto mode とサンドボックスの組み合わせで Bash を自動承認させていた方や、スキルのフックで承認していた方は、更新後に確認が増える可能性があるため、許可ルールを見直す必要があります。

#### セキュリティ: managed settings に WebFetch とサンドボックスの管理項目を追加

managed settings に次の 2 項目が追加されました。

- `permissions.webFetchAllowRulesSkipAsk`: 他のすべてのサイトで確認を求めるルールがあっても、許可したサイトは確認なしで取得します
- `sandbox.allowManagedExcludedCommandsOnly`: サンドボックスからコマンドを除外できるのは管理者だけになります

managed settings を配布している管理者にとっては、WebFetch の許可サイトとサンドボックスの除外コマンドを管理者側で決められるようになった点が有用です。

### アップデート内容

#### 新機能

- `/workflows` で `p` を押すと、失敗したワークフローや停止したワークフローを再開できるようになりました。完了済みのエージェントは再実行されません
- フルスクリーンモードで、ドラッグせずに Shift-click でテキストを選択できるようになりました。開始位置をクリックし、終了位置を Shift-click します。Shift-click を Claude Code に渡すターミナルで動作します
- サブスクリプション利用者向けに、fast mode が利用クレジット（usage credits）を消費することを知らせる通知を追加しました。fast mode がオンのときの起動時と `/fast` で表示されます
- safeguards が暗号解読（cryptanalysis）と判定したメッセージで、モデルを自動で切り替える仕組みを追加しました。Fable 5.2 は Fable 5.1 に、Opus 5.5 は Opus 5 に切り替わります
- Anthropic の Enterprise Admin Console で管理されている組織向けに、`/login` に Workforce Identity（Vertex AI）と Microsoft Entra ID（Foundry）によるサインインを追加しました。gcloud や az によるサインインを置き換えます
- managed settings に `permissions.webFetchAllowRulesSkipAsk` を追加しました。設定すると、他のすべてのサイトで確認を求めるルールがあっても、許可したサイトは確認なしで取得します
- managed settings に `sandbox.allowManagedExcludedCommandsOnly` を追加しました。設定すると、サンドボックスからコマンドを除外できるのは管理者だけになります
- tool・permission・Stop の各フックが受け取る情報に `model` と `context_window.context_window_size` を追加しました
- OpenTelemetry に、どのプロバイダーでも同じ名前でモデルを示す `canonical_model`、リクエストごとのコストとコンテキストウィンドウサイズ、読み込めなかったプラグインのイベントを追加しました
- Bedrock と Vertex で、リージョン設定がモデルに合わない場合や、モデル設定の一部にだけ `[1m]` が付いている場合に警告を表示するようにしました
- [VS Code] 最近のターミナルコマンドとその出力を Claude が参照するツールと、開いているタブを一覧するツールを追加しました。許可ルールで、それぞれ確認を求めるようにしたり無効にしたりできます
- [Claude Code on the web] 新しいクラウドセッションと Remote Control セッションの大半で、実行中のサブエージェントのパネルにメッセージ入力欄を追加しました（Remote Control は Claude Code v2.1.339 以降が必要）
- [Claude Code on the web] セルフホスト環境でキュー待ちのセッションが、すでに失敗したランナーから外されている場合に、管理者向けの "Retry on any runner" オプションを追加しました
- [Remote Control] claude.ai/code のモデルメニューに Fast mode の切り替えを追加しました。fast mode を使えるセッションで表示されます（Claude Code v2.1.340 以降が必要）
- [Claude Tag] Slack の Claude Tag が、Team プランと Enterprise プランでベータから一般提供（GA）になりました

#### 改善

- 起動を改善し、プロンプトが最大 2 秒早く表示されるようになりました
- スクリーンリーダーモードで、MCP の質問とフォーム、タブ、`/diff` が選択中の項目を読み上げるようになりました。プロンプトでは Ctrl+C でテキスト欄をクリアできます
- スクリーンリーダーモードで、上下キーで `/` と `@` の候補を移動できるようになりました。Enter でコマンドが実行されるのは、矢印キーで選んだ場合か完全な名前を入力した場合だけです
- 自動生成されるセッションタイトルが、作業の目的を表すようになりました
- `ANTHROPIC_BASE_URL` のプロキシ経由の場合に、サブエージェントのステータスラインが使うトークンが大幅に減りました
- plan mode の挙動を変更しました。Explore エージェントと Plan エージェントを使うかどうかを Claude が判断し、適切な進め方がはっきりしない場合にだけ plan mode を提案します
- Claude が質問した後の挙動を変更しました。同じ応答内で予定していた他のアクションは実行されず、回答を踏まえて Claude が改めて判断します
- auto memory を変更し、「コミットしたら必ず push して」のように記憶させた許可に基づいて、毎回確認せずに行動できる挙動に戻しました
- `/release-notes` を `/changelog` に変更しました。前回の更新以降の変更を表示し、検索もできます。旧名も引き続き使えます
- `claude login` と `claude logout` が、セッションを開始する代わりに `claude auth login` と `claude auth logout` を案内するようになりました
- Bedrock と Vertex の `/model` で、`ANTHROPIC_DEFAULT_OPUS_MODEL` などの設定で固定したバージョンより古いバージョンも一覧に表示するように変更しました。独自の一覧にするには `modelPicker` を使います
- macOS の managed preferences プロファイルで、`Settings` の下にある `cleanupPeriodDays` と `desktopSessionCleanupPeriodDays` が、2.1.341 より前と同様に再び無視されるようになりました。これらは `Settings` の外に設定します
- macOS の computer use で、新しいプロンプトを入力したときに、過去 24 時間に許可したアプリを再び使えるようになりました
- サンドボックスが PATH 上の `@anthropic-ai/sandbox-runtime` を探すように変更しました。Java ツールがネットワークに接続できなくなった場合は、`--prefix ~/.npm-global` を付けて再インストールします
- Claude Desktop の管理者向けの変更です。`allowedWorkspaceFolders` だけでサンドボックスが有効になっている場合、Code タブのサンドボックス化されたコマンドが保存済みの SSH やクラウドのログイン情報を再び読めるようになりました
- Windows で、`~/.claude` がネットワーク共有にリンクされている場合などいくつかの構成では、`claude purge` がデータを残したまま終了ステータス 1 で終了するように変更しました。削除すべきものが出力に一覧表示されます
- [VS Code] Claude の応答中の CPU 使用率と、長い、コンパクト化済みのセッションを開く速度を改善しました
- [VS Code] 狭いチャットパネルで、許可プロンプトや質問の No と Submit が画面外に出にくくなりました
- [Claude Code on the web] /autocompact で設定したサイズが、同じモデルを使う以降のクラウドセッションの大半で保存されるようになりました（ターミナルや VS Code では v2.1.340 以降が必要）
- [Claude Code on the web] 単発・Run now・API トリガーのスケジュールタスク実行で、起動時の一時的な問題の大半が失敗ではなくリトライされるようになりました
- [Claude Code on the web] クラウドセッションで目的のリポジトリにアクセスできない場合のカードがリポジトリ名を表示できるようになり、"See how to fix" で GitHub アクセスのチェックが開くようになりました
- [Claude Code on the web] GitHub のメールアドレスが未確認でリポジトリやブランチを読み込めない場合のメッセージに、GitHub のメール設定へのリンクを追加しました

#### セルフホストランナー向けの変更

breaking と明記された変更は後述の「破壊的変更・要対応」にまとめています。

- セッション開始の各ステップにかかった時間と、失敗した `PreToolUse` フックがチェックしなかったツール呼び出しについてのログ行とメトリクスを追加しました
- Anthropic があるセッションのランナー起動を試みるのをやめたときと、`--exec-path` に実行できないファイルが指定されたときの警告を追加しました
- 保持したディスク上で `--push-outcome-on-release` を指定したセッションを再開すると、古いファイルのコピーによってコミット時にチームメイトの作業が取り消されることがあります。セッションごとに新しいディスクを使います
- `--push-outcome-on-release` で、push が遅い場合にセッションが最大 15 分間保持されることがあります。ランナーの停止には少なくとも 110 秒を確保します
- オンデマンドのランナーが登録を試み続けるようになり、その間は `/healthz` が応答しません。liveness probe には 2 分以上の猶予を設定します
- ホストの `settings.json` にあるバックグラウンドフックが、プロジェクトに同じフックがあっても実行されるようになりました。1 か所にまとめないと 2 回実行されることがあります
- アラートが照合している可能性があるログ行を変更しました。ランナー終了時は `account workload drained`、ほかに `RefreshToken call:` と `IssueSessionToken call:` を確認します

#### 修正（主要なもの）

安定性・操作性に関わる修正を中心に抜粋します。

- **npm install で古い版がインストールされる問題を修正**: Node.js 18 と 20 で `npm install` すると 6 月公開の 2.1.197 がインストールされる問題を修正しました。バージョンを固定していなければ現行版が入ります
- **大きな MCP ツールで "Prompt is too long" から進まなくなる問題を修正**: MCP ツールが大きすぎて 1 回のリクエストに収まらない場合に、会話が "Prompt is too long" のまま進まなくなる問題を修正しました（anthropics/claude-code#102389）
- **MCP サーバーが設定修正後もスキップされる問題を修正**: MCP サーバーの設定を直した後も最大 15 分間スキップされる問題と、スリープから復帰したときにローカル MCP サーバーへの長い呼び出しがタイムアウトする問題を修正しました
- **ローカル MCP サーバーの停止時に無関係なプログラムが終了される問題を修正**: macOS と Linux で、Claude Code がローカル MCP サーバーを停止する際に、無関係なプログラムが終了されることがある問題を修正しました
- **rewind がユーザー自身の変更を上書きする問題を修正**: Claude によるファイル編集が拒否された後に、rewind がそのファイルへのユーザー自身の変更を上書きする問題を修正しました
- **バックグラウンドフックの失敗が表示されない問題を修正**: バックグラウンドフックが通知なく失敗する問題を修正しました。失敗が表示されるようになり、終了コード 2 で終了した `async` フックのメッセージが Claude に渡されます
- **worktree で通常の Bash コマンドが拒否される問題を修正**: worktree のセッションとサブエージェントが、ループや `source` などの通常の Bash コマンドを拒否する問題を修正しました
- **大きなファイルの編集でメモリー使用量が大きくなる問題を修正**: Claude が非常に大きなファイルを編集するセッションで、プロンプトのたびにメモリー使用量が大きくなる問題を修正しました
- **地味に嬉しい修正**: Windows で、日本語・中国語・韓国語のコマンド出力が文字化けする問題と、PowerShell でのダウンロードや zip コマンドが遅い問題が修正されました。日本語環境の Windows で Claude Code を使っている方には、表示の読みやすさに直結する修正です
- このほか、プラグインとマーケットプレイス、Bedrock・Vertex・Foundry での `/model`、サブエージェントと worktree、Remote Control とクラウドセッション、VS Code 拡張、セルフホストランナーなど、多数の細かな不具合が修正されています。

#### 破壊的変更・要対応

##### CHANGELOG で breaking と明記された変更（6 件）

**無効な値を持つ managed `sandbox` 設定が無視されなくなりました**（CHANGELOG の表記は「breaking, since 2.1.283」）

無効な値を持つ managed `sandbox` 設定が無視されなくなり、コマンドを制限したり起動を止めたりすることがあります。`claude doctor` でそうした値の大半を一覧できます。以下は、CHANGELOG の表記にある 2.1.283 前後の挙動差を示す例です。

変更前:

```
managed settings の sandbox に無効な値がある → その値は無視される
```

変更後:

```
managed settings の sandbox に無効な値がある → 無視されず、コマンドが制限されたり起動が止まったりすることがある
確認: claude doctor（無効な値の大半を一覧表示）
```

**セルフホストランナーの breaking 変更（5 件）**

| 対象 | 変更後の挙動 | 影響を受ける条件・対応 |
| --- | --- | --- |
| Claude Code が git に渡す内容 | 渡す内容が変わりました | git の代わりに独自の `git` スクリプトを置き、未知の操作をブロックしている場合、セッションやプラグインのインストールが失敗することがあります |
| ランナーの `--base-dir`（macOS・Linux） | そのディレクトリを編集できるセッションの条件が変わりました | 他のサンドボックス化されたセッションは、そのディレクトリ内で開始するか、ユーザー設定または managed settings で許可する必要があります |
| `--hooks-dir` | そのフォルダのハングまたはエラーが 60 秒間続くと、ランナーやセッションが起動に失敗することがあります | `--hooks-dir` を指定しているランナーが対象です |
| ラッパーの `--system-prompt`・`--append-system-prompt`（breaking, in 2.1.283） | テキストがサーバーのプロンプトに追加されます | 置き換えるには各フラグの `-file` 形式を使います |
| TLS を検査するプロキシの背後の Anthropic 管理の git（breaking, since 2.1.283） | `GIT_SSL_NO_VERIFY` では足りなくなる場合があります | `GIT_SSL_CAINFO` にプロキシの CA ファイルを指定します |

`--system-prompt` の扱いについて、2.1.283 前後の挙動差を示す例です（`-file` 形式のフラグ名は、v2.1.345 の `claude --help` にある `--system-prompt[-file]` の表記で確認しました）。

変更前（置き換えのつもりで指定していた例）:

```
--system-prompt "独自のシステムプロンプト"
```

変更後:

```
## テキストはサーバーのプロンプトに追加される
--system-prompt "独自のシステムプロンプト"
## 置き換える場合は -file 形式を使う
--system-prompt-file ./prompt.txt
```

TLS を検査するプロキシの背後で使う場合の設定例です（CA ファイルのパスは例です）。

変更前:

```
export GIT_SSL_NO_VERIFY=true
```

変更後:

```
export GIT_SSL_CAINFO=/path/to/proxy-ca.pem
```

##### 挙動の変更と更新前の対応（breaking の表記なし）

次の 3 件は CHANGELOG で breaking とは書かれていませんが、既存の設定や運用に影響するためここにまとめます。

**auto mode がスキル・コマンド・エージェントのフックによる承認を無視するようになりました**

|  | 変更前 | 変更後 |
| --- | --- | --- |
| スキル・コマンド・エージェントのフックによる承認 | auto mode でも承認として扱われる | 無視される |
| 設定ファイルとプラグインのフックによる承認 | 承認として扱われる | 引き続き承認として扱われる |

**auto mode でサンドボックス化された Bash コマンドもチェックされるようになりました**

以下は設定例です。

```
{
  "sandbox": {
    "autoAllowBashIfSandboxed": true
  }
}
```

変更前は、auto mode でもこの設定によってサンドボックス化された Bash コマンドが承認されていました。変更後は、auto mode ではこの設定による自動承認が行われず、他のコマンドと同様にチェックされます。`Bash` 全体に ask ルールがあれば、これらのコマンドでも確認を求めます。

**Workforce Identity の管理者は、利用者の更新前にリダイレクトアドレスの登録が必要です**

`/login` の Workforce Identity によるサインインを使う場合、利用者が更新する前に、`/gateway-sign-in/callback` で終わるリダイレクトアドレスを ID プロバイダーに登録する必要があります。登録しないと利用者がサインインできません。

### Claude Duet から Claude Code セッションを開始してみた

claude.ai の Web 版 Claude Duet から Claude Code のクラウドセッションを開始し、Duet からそのセッションへメッセージを送ってみました。Duet の画面操作は筆者が手動で行い、Claude Code 側の記録は claude.ai/code（Claude Code on the web）で確認しています。Claude Code の CLI は使っていません。画像は、メールアドレス・組織名・リポジトリ名・予定などを塗りつぶしています。

今回の操作の流れは次のとおりです。

#### Duet を開く

claude.ai のサイドバーの「その他」に「Claude Duet」があり、新しいタブで開きます。

![](images/img-02-262174.webp)

Web で続けると、5 ステップのオンボーディングが表示されます。2 ステップ目では、Claude アカウントに接続されているため、チャット、プロジェクト、コーディングセッションを横断して連携できると説明され、表示例に「Claude Code を確認しました」が含まれます。画面下部には、ご利用中のプランの使用量の上限が適用される旨が表示されます。

![](images/img-03-d151bd.webp)

3 ステップ目では、データの扱いが説明されます。チャット、プロジェクト、コーディングセッションを読み取り、その一部では操作も行うこと、組織のオーナーが Claude のメモを読めることや Claude Duet のその他のデータを閲覧する場合があることが書かれています。

![](images/img-04-4bb1a7.webp)

4 ステップ目には、機密情報の共有や重要な操作の前に確認を求めるよう設計されているものの見落とす場合もある、という注意書きがあります。最後のステップでは、claude.ai で接続済みのコネクタがそのまま引き継がれることと、健康や金融関連のコネクタも含め、ほぼすべてのコネクタで確認を求めずに読み取りや操作を行える旨が表示されます。

![](images/img-05-e6b36f.webp)

#### Duet のホーム画面

オンボーディングを終えると、Duet は接続済みのコネクタ（Gmail・カレンダー・Slack）の内容から筆者の仕事の傾向をまとめ、「3つのアイデアをタスクページに置いておきました」と提案タスクを表示しました。

![](images/img-06-6f222b.webp)

#### Claude Code のセッションを開始する

サイドバーの「セッション」から新規セッションを作成すると、「Claude Code のセッションを開始」ダイアログが開きます。場所に「クラウド」を選ぶと、リポジトリの選択欄と最初のメッセージの入力欄が表示されます。「自分のコンピューター」でセッションを開始するには、デバイスでの本人確認が必要と表示されていました。画面では権限モードに「自動」が選ばれています。

![](images/img-07-2a8ea1.webp)

検証用のリポジトリを選び、「このリポジトリについて解説して」と入力してセッションを開始しました。セッションは Duet の画面内に「Repository overview」というタイトルで開き、「クラウド・解決済み」と表示されました。リポジトリの中身（`CLAUDE.md` のみ）とそこに書かれたルールを読み取った解説が返り、画面下部の入力欄は「Claude Code にメッセージを送信」、権限モードは「自動」、モデルは「Opus 5.5・中」になっています。

![](images/img-08-4ea54e.webp)

#### Duet からセッションにメッセージを送る

Duet のメインのチャットで「Repository overview のセッションに、作業ブランチ名を教えてと伝えて」と依頼すると、送信前に確認カードが表示されました。カードには、送信先（Repository overview）、Duet が作成した文面（「作業ブランチ名を教えてください。」）、このセッションへの送受信を対象とする「メッセージを常に許可」のトグル、「拒否する」「今回のみ許可」のボタンがあります。あわせて、Duet のチャットのコンテキストがセッションと共有されることがあり、Duet のチャットを削除してもそのコンテキストはセッションから削除されない旨が記載されています。

公式の発表では毎回の許可カードなしでメッセージを送れると説明されていますが、今回の 1 回目の送信では確認カードが表示されました。「メッセージを常に許可」をオンにすることも可能です。

![](images/img-09-6d03d4.webp)

「今回のみ許可」を選ぶと、Duet は「伝えました。返事が来たらお知らせしますね。」と返しました。返事を待つ間に、セッションの直前の記録から作業ブランチ名を先に伝え、その後「Repository overview から返事が来ました。作業ブランチは claude/amazing-tesla-ohon5r です。ファイルはまだ変更していないので、ブランチはまだ作成もプッシュもしていないそうです。」と、セッションからの返事を報告しました。

![](images/img-10-2a61f8.webp)

#### Claude Code 側の記録

claude.ai/code を開くと、Duet から開始した「Repository overview」がセッション一覧に並んでいました。セッションの中では、Duet から届いたメッセージが「別のセッションからのメッセージ　Project coordinator ("Claude")」として表示され、続けて「別のセッションにメッセージを送信しました」と返信の記録が残っています。

![](images/img-11-b839c6.webp)

なお、Duet の画面内に開いたセッションの入力欄から同じ依頼を送った場合は、Claude Code が「Repository overview」は自分自身のセッションだと判断し、メッセージを送らずにその場で回答しました。Duet 経由でセッションに伝言するときは、Duet のメインのチャットから依頼します。

Duet が依頼を言い換えて Claude Code セッションに送り、返事をまとめて報告するところまで進めてくれたので、複数の Claude Code セッションを並行して動かしているときの状況確認を Duet に任せられそうです。

### 最後に

v2.1.345 は 105 件の変更のうち 52 件が修正で、auto mode と sandbox の承認挙動の変更や、セルフホストランナーの破壊的変更など、管理者が更新前に確認すべき項目も含まれています。同じ日に Claude Duet がリサーチプレビューを終え、Claude Code のセッションを Duet から開始して指示できるようになりました。Claude Code を直接操作する場面に加えて、ほかのアプリから Claude Code に作業を頼む使い方が増えていきそうです。

auto mode やサンドボックス、セルフホストランナーを使っている方は「破壊的変更・要対応」を確認したうえで、アップデートして試してみてはいかがでしょうか。

### 参考文献

<https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md>

<https://code.claude.com/docs/en/changelog>

<https://www.npmjs.com/package/@anthropic-ai/claude-code>

<https://claude.com/changelog/claude-duet-out-of-research-preview>

<https://claude.com/resources/articles/claude-duet-waitlist-lifted>

<https://dev.classmethod.jp/articles/20261210-cc-updates-v2-1-341/>
