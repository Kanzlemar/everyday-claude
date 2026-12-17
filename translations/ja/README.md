# Everyday Claude（日本語版）

> これは [Everyday Claude](../../README.md) の日本語版 README です。スキル自体は英語で書かれていますが、日本語で話しかければ Claude は日本語で答えます。

**実生活の面倒な手続きに対応する、テスト済みの Claude スキルを国別に。**

苦情の申し立て、陳情書、契約の解約、情報開示請求。各スキルは、**特定の国**で一つの手続きがどう行われるのかを Claude に教えます。正しい書式、担当する窓口、押さえておくべき期限。ZIP をダウンロードして Claude に追加すれば、あとは自分の言葉で頼むだけ。プログラミングは不要です。

🌐 **[ウェブサイト](https://potatohh.github.io/everyday-claude/)**（英語） · 🗺️ **[あなたの国を追加する](../../ADD-YOUR-COUNTRY.md)** · 🗳️ [次に対応する国に投票](https://github.com/Potatohh/everyday-claude/discussions/24) · [English](../../README.md) · [Türkçe](../tr/README.md) · [Español](../es/README.md)

> **これは情報提供であり、法的助言ではありません。** スキルは手順の理解と書面の作成を手助けしますが、弁護士や無料の法律相談の代わりにはなりません。法律や金額は変わります。各スキルの最後に公式の情報源があるので、自分に当てはまる期限を必ず確認してください。これらの制度に詳しい方（弁護士、相談員など）や実際に手続きを経験した方は、[スキルのレビュー](../../REVIEWING.md)にご協力ください。お名前を掲載します。

<p align="center"><img src="../../docs/img/demo.svg" width="760" alt="ユーザーが漏水する食洗機について支離滅裂なリクエストを入力すると、トルコの消費者苦情スキルを使った Claude が、正しい窓口、ユーザーの権利、次のステップを示し、何も捏造せずに通知文面を作成する様子。"></p>

---

## 対応している国

公文書の手続きは国ごとに異なり、一般的な回答では担当窓口や期限を間違えがちです。これらのスキルは現地のルールを知る人々が書いており、法的な事実にはすべて公式ソースを付けています。

| 国 | スキル | 内容 | 作成者 |
| --- | --- | --- | --- |
| 🇹🇷 トルコ | [turkey-official-petition](../../skills/turkey-official-petition/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-official-petition.zip) | 自治体、学校、SGK、税務署への *Dilekçe*（陳情書）：書式、法定期限、提出先 | [@Potatohh](https://github.com/Potatohh) |
| 🇹🇷 トルコ | [turkey-consumer-complaint](../../skills/turkey-consumer-complaint/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-consumer-complaint.zip) | 不良品やサービスのトラブル：販売者への催告、Tüketici Hakem Heyeti（消費者仲裁委員会）への申立て、年間請求上限、異議申し立ての期限 | [@Potatohh](https://github.com/Potatohh) |
| 🇹🇷 トルコ | [turkey-tenant-letter](../../skills/turkey-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/turkey-tenant-letter.zip) | 敷金の返還や修繕の依頼：請求の書面、公証人役場経由の催告、預金口座と3か月ルール、必須の調停 | [@Potatohh](https://github.com/Potatohh) |
| 🇩🇪 ドイツ | [germany-tenant-letter](../../skills/germany-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-tenant-letter.zip) | *Mietkaution*（賃貸保証金）の返還や修繕の依頼（*Mängelanzeige*）：ドイツ式の文面、3か月の上限、法定期限がない点、家賃減額のリスク、Mieterverein / Beratungshilfe / Mahnbescheid。*ドイツ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇩🇪 ドイツ | [germany-benefits-objection](../../skills/germany-benefits-objection/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-benefits-objection.zip) | Jobcenter、Agentur für Arbeit、Elterngeld（育児手当）、健康保険、Kindergeld（児童手当）の決定への不服申立て（*Widerspruch* / *Einspruch*）：1か月の期限、不服申立てでも減額が止まらないケース、*Überprüfungsantrag*、無料の相談先。*ドイツ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇩🇪 ドイツ | [germany-immigration-office](../../skills/germany-immigration-office/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-immigration-office.zip) | 在留許可の有効期限が迫っているのに *Ausländerbehörde*（外国人局）の予約が取れない：期限内の申請で旧許可の効力を維持する方法、雇用主向けの *Fiktionsbescheinigung*、リマインダー、渡航のリスク、無料の相談先。*ドイツ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇩🇪 ドイツ | [germany-broadcast-fee](../../skills/germany-broadcast-fee/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/germany-broadcast-fee.zip) | *Rundfunkbeitrag*（放送受信料、いわゆる「GEZ」）：受給者向けに最大3年前まで遡れる免除、転出時の登録解除、*Festsetzungsbescheid*（賦課決定）への不服申立て、強制執行が始まったときの対処。*ドイツ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇩🇪 ドイツ | 📭 *募集中* | *Kündigung*（携帯電話、ジム、インターネット契約の解約） | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/8) |
| 🇮🇳 インド | 📭 *募集中* | 情報公開請求（RTI）の申立て | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/9) |
| 🇬🇧 イギリス | 📭 *募集中* | カウンシル（行政区）への手紙（修繕、住民税、駐車違反の不服申立て） | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/7) |
| 🇺🇸 アメリカ | [us-tenant-letter](../../skills/us-tenant-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-tenant-letter.zip) | 敷金の返還や修繕の依頼：請求の書面、修繕依頼文、CA・NY・TX・FL・WA・AZ・NJ・IL 各州の期限（他州の調べ方も解説）、家賃の支払い保留が危険な理由、建築基準の執行、少額訴訟。*アメリカ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇺🇸 アメリカ | [us-debt-credit-letter](../../skills/us-debt-credit-letter/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-debt-credit-letter.zip) | 債権回収会社への対応（期限内の債務確認・異議、連絡停止の請求、古い債務、訴えられた場合の対処）とクレジットレポートの誤り（Equifax・Experian・TransUnion への異議申し立て、なりすまし被害）。*アメリカ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇺🇸 アメリカ | [us-health-insurance-appeal](../../skills/us-health-insurance-appeal/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-health-insurance-appeal.zip) | 医療保険の支払い拒否への不服申立て（請求や事前承認の却下、「医学的に必要でない」の判断）：緊急の申立て、180日以内の社内申立て、独立系外部審査、医師の診断書、無料の相談先。Medicare と Medicaid はそれぞれ専用の制度へ案内。*アメリカ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇺🇸 アメリカ | [us-unemployment-appeal](../../skills/us-unemployment-appeal/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-unemployment-appeal.zip) | 州の失業給付（UI）の不支給決定や過剰支給への不服申立て：通知に記載された短い期限、週次申請の継続、電話審理とその準備、過剰支給の免除。*アメリカ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇺🇸 アメリカ | [us-billing-dispute](../../skills/us-billing-dispute/SKILL.md) · [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/us-billing-dispute.zip) | 請求の誤りへの対応：クレジットカードの請求誤り通知（60日以内）、デビットカードや銀行口座の誤り、チャージバック、盗難カード、詐欺や決済アプリ、販売業者への返金を求める書面。*アメリカ在住の方によるレビューはまだです：[レビューに協力する](https://github.com/Potatohh/everyday-claude/issues/new?template=country-skill.yml)* | [@Potatohh](https://github.com/Potatohh) |
| 🇺🇸 アメリカ | 📭 *募集中* | 少額訴訟向けの請求の書面 | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/19) |
| 🇧🇷 ブラジル | 📭 *募集中* | 企業や Procon への *reclamação*（苦情申立て） | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/20) |
| 🇪🇸 スペイン | 📭 *募集中* | *hoja de reclamaciones*（苦情用紙）提出後のフォローアップ | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/21) |
| 🇲🇽 メキシコ | 📭 *募集中* | Profeco への苦情申立て | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/22) |
| 🇮🇩 インドネシア | 📭 *募集中* | 消費者苦情レター | [担当を宣言 →](https://github.com/Potatohh/everyday-claude/issues/23) |
| 🌍 **あなたの国** | | お住まいの地域の手続きの流れをご存知ですか？ | **[追加する →](../../ADD-YOUR-COUNTRY.md)** |

**国を追加するのにプログラミングは不要です。** 手続きの流れは知っていても法律には詳しくない、という方も大丈夫。15分ほどで知っていることを共有していただければ、公式ソースの確認をお手伝いします。あるいは、スキル全体を1時間ほどで書き上げることもできます。どちらの場合でも、マージ前にこちらでテストを行い、あなたの名前が表に載ります。[やり方はこちら](../../ADD-YOUR-COUNTRY.md)。

🗳️ **次はどの国に対応すべき？** [投票でリクエスト](https://github.com/Potatohh/everyday-claude/discussions/24)（無料の GitHub アカウントでワンクリック）。リストにない国は、コメントで教えてください。

## どの国でも使えるスキル

日常の文章作成全般に使えるスキルです。どの言語で書いても、その言語で返信します。

| スキル | 内容 | ダウンロード |
| --- | --- | --- |
| [formal-letter](../../skills/formal-letter/SKILL.md) | 企業、家主、学校、役所への苦情・返金・修繕・異議申し立てのレター。返信がない場合の対処法も解説 | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/formal-letter.zip) |
| [plain-language](../../skills/plain-language/SKILL.md) | 契約書、役所からの手紙、医療レポートを平易な言葉で説明し、期限やリスクを指摘 | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/plain-language.zip) |
| [professional-email](../../skills/professional-email/SKILL.md) | まとまっていないメモを、短く丁寧で伝わりやすいビジネスメールに仕上げる | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/professional-email.zip) |
| [resume-builder](../../skills/resume-builder/SKILL.md) | 特定の求人に合わせて、履歴書とカバーレターを国ごとの慣習に沿って作成・改善 | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/resume-builder.zip) |
| [meeting-notes](../../skills/meeting-notes/SKILL.md) | 散らかったメモや書き起こしを、決定事項・タスク・フォローアップメッセージに整理 | [⬇ ZIP](https://github.com/Potatohh/everyday-claude/releases/latest/download/meeting-notes.zip) |

## 使い方

**Claude アプリで使う**（claude.ai、デスクトップ、スマートフォン。Anthropic のヘルプページによると無料プランでも利用可能。私たちのテストは Pro プランで実施）：上の ZIP をダウンロードし、**Customize → Skills** からアップロードします（メニュー名は変わることがあります。2026年12月のテストでは、トルコ語の画面で *Keşfet → Eklentileriniz → Ekle* にありました）。解凍はしないでください。[手順ガイド](../../guides/08-skills-in-the-claude-app.md)（英語）。

**Claude Code で使う：** すべてのスキルを一度にインストールできます：

```
/plugin marketplace add Potatohh/everyday-claude
/plugin install everyday-skills@everyday-skills
```

あとは普通に頼むだけです。*「家主が敷金を返してくれない。手紙を書くのを手伝って」*と伝えれば、Claude が合うスキルを判断してそれに従ってくれます。

## 他の AI ツールで使う

スキルはオープンな [Agent Skills](https://agentskills.io) 形式のテキストファイルなので、Claude 以外の多くのツールでも同じファイルを読めます：OpenAI Codex、OpenCode、ZCode、Antigravity CLI、Gemini CLI、Qwen Code、GitHub Copilot、Cursor / Grok Buildなど。ほとんどのツールでは、スキルのフォルダをホームフォルダの共有フォルダ `.agents/skills` にコピーするだけです。

- **私たちがテストしたツール（2026年12月16〜17日、コマンドライン版）：** 各ツールにスキルごとに1件、計17件の依頼を出しました。Antigravity、Amp、Copilot、Kiro、Codex は17件中17件で正しいスキルを自分で選びました。Grok Build は無料の利用上限に達する前に実行できた13件中13件、OpenCode と Goose は17件中15件、Cline は17件中9件で、残りはスキル名を指定すると動きました。採点した回答のうち、読み込んだスキルを完全に無視したものはありませんでしたが、多くは一部のルールを省き、ルールや曜日を間違えたものもありました。Qwen Code も正しいスキルを選びましたが、7件の回答が API エラーで途中で止まり、無関係な依頼でのチェックもできなかったため、まだ検証済みとはしていません。各依頼は1回ずつ実行し、採点したのは独立した第三者ではなく、このプロジェクトの AI アシスタントです。[テスト記録](../../evals/runs/2026-12-16-other-tools-compat.md#third-round-all-17-skills-16-and-17-december-2026)（英語）
- **Codex：** 17 件の依頼すべてで正しいスキルを自分で開き、無関係な依頼ではどのスキルも開きませんでした。テストは Windows 上の Codex CLI のプレリリース版で行いました。最初のテストでのファイル読み込みの失敗は、おそらく私たちのテスト環境が原因でした（[テスト記録](../../evals/runs/2026-12-16-other-tools-compat.md#codex-cli-17-skill-run-17-december-2026)、英語）。
- **その他：** 公式ドキュメントでは同じ形式に対応していますが、**利用はまだ検証されていません**。

インストール・更新・削除の手順（Windows、Mac、Linux。1つでも全部でも）：[ガイド](../../guides/11-use-with-other-ai-tools.md)（英語）。各ツールの状況と公式ドキュメント：[互換性の表](../../README.md#use-with-other-ai-tools)（英語）。これらのツールを使っている方は、スキルを試して[結果を報告](https://github.com/Potatohh/everyday-claude/issues/new?template=compatibility-report.yml)してください（約10分、コード不要）。

## 実際の動き

**あなたの入力：**

> 上司へのメール。木曜は無理、歯医者。レポートは代わりに水曜までに仕上げる。午前10時の顧客コール、誰かに代わってほしい

**Claude の返信**（**professional-email** を使用）：

> **件名：** 木曜休業のお知らせ：レポートは水曜に前倒し
>
> Sarah さん
>
> 木曜日に歯医者の予約があるため、お休みさせていただきます。進捗に影響が出ないよう、レポートは水曜までに仕上げます。午前10時の顧客コールを代わってご担当いただける方はいますか？水曜に内容をご説明いたします。
>
> よろしくお願いいたします。
> Alex

スキルは、推測できない情報（上司の名前など）を勝手に作るのではなく、質問して確認します。

## なぜこのプロジェクトを作ったのか

私は一日中 AI と話しています。用事の外出中でも、スマートフォンで AI に質問するほどです。だからこそ、AI をいつ信頼し、いつ疑うべきかが分かります。

私と同じように AI と付き合っていない人たちのために作りました。キャリアを積んできた方々が、Claude に助けを求めながらも、*「この答え、本当に正しいの？」*という不安を抱えている。その不安を抱えたままではなく、Claude の答えをどこで確認すればいいのかも分かる状態で、仕事に取り組んでもらいたいのです。

私自身はプログラマーではありません。このプロジェクトは Claude Code と一緒に運営しています。テストしていないものは信用しない主義なので、すべてのスキルをリリース前にテストしています。

## スキルのテスト方法

すべてのスキルはリリース前にテストされます。皆さんから寄せられたスキルも同じです：

1. **ひっかけテストリクエスト。** 深く考えずに答えると間違える、現実的なリクエストを用意します。例えば、担当外の窓口に交通反則金の不服を申し立てるケース、見落とされがちな期限など。それぞれに合否基準を文章で定めています。
2. **独立した新規テスター。** スキルのファイルだけを持つ新しい Claude エージェントが各リクエストに回答し、別のエージェントがその回答を基準に照らして採点します。
3. **修正して再テスト。** すべてのケースに合格するまで繰り返します。

限界についても明確にしておきます。各ケースは1回の実行で、弁護士ではなく AI エージェントが文章化された基準に基づいて採点するものです。スキルは、重要な事項は専門家に確認するよう利用者に促しています。テスト基準の変更は [test-cases.md](../../evals/test-cases.md#changes-to-the-pass-criteria) に記録し、すべてのテストケースと採点ログは [evals/](../../evals/) で公開しています。

スキルが間違えるケースを見つけましたか？[Issue を立てて](https://github.com/Potatohh/everyday-claude/issues/new/choose)ください。テストとして追加します。

## Claude は初めて？初心者向けガイド

コードを書かない方のための、平易な英語のガイドです。まずは **[Start here](../../guides/00-start-here.md)**（英語）からどうぞ。

> ガイドは現在英語のみです。以下のリンクは英語版のガイドを指しています。

| # | ガイド | 学べること |
| --- | --- | --- |
| 0 | **[はじめに：最初の15分](../../guides/00-start-here.md)** | Claude Code は必要？インストール、練習用フォルダ、安全な最初のタスク3つ |
| 1 | [Claude Code とは？](../../guides/01-what-is-claude-code.md) | Claude と Claude Code の違い、コードを書かない人にできること |
| 2 | [プラグインのインストール](../../guides/02-installing-plugins.md) | プラグインを安全に見つけて、インストールし、削除する方法 |
| 3 | [MCP とは？使わないサーバーの整理](../../guides/03-what-is-mcp.md) | MCP サーバーの一覧表示と削除 |
| 4 | [トークンの節約](../../guides/04-saving-tokens.md) | Effort レベル、UltraCode、使用制限を長持ちさせる方法 |
| 5 | [セキュリティ：設定をチェックしよう](../../guides/05-security.md) | 「無料 Claude」プロキシ設定のリスク |
| 6 | [スキルとは？どう書くの？](../../guides/06-writing-skills.md) | コードなしで自分のスキルを書く方法 |
| 7 | [用語集](../../guides/07-glossary.md) | Token、MCP、prompt、repo… を平易な言葉で解説 |
| 8 | [これらのスキルを Claude アプリで使う](../../guides/08-skills-in-the-claude-app.md) | ZIP をダウンロードしてアップロード：Claude Code は不要 |
| 9 | [プライバシー：共有してよいもの、いけないもの](../../guides/09-privacy.md) | 絶対に貼り付けてはいけないもの、プレースホルダー、押さえるべきプライバシー設定 |
| 10 | [長い PDF や文書を要約する](../../guides/10-summarise-a-pdf.md) | ファイルをドラッグして、用意されたリクエストを貼り付けるだけ：無料プランで動作 |
| 11 | [これらのスキルを他の AI ツールで使う](../../guides/11-use-with-other-ai-tools.md) | Codex、OpenCode、ZCode、Gemini、Copilot など：インストール・更新・削除（英語） |

## コントリビュート

**最も役に立つのは、あなたの国を追加することです。** [国を追加する](../../ADD-YOUR-COUNTRY.md)：知っていることを15分で共有するか、スキルを1時間ほどで書くか。コーディングは不要で、マージ前にこちらでテストし、上の表にあなたの名前が載ります。

もっと手軽な貢献（5〜30分）なら：formal-letter の[国別メモ](https://github.com/Potatohh/everyday-claude/issues/15)にあなたの国の行を追加する、README を翻訳する、誤字を直す、[USE-CASES.md](../../USE-CASES.md) で Claude の活用例を共有する。タスク一覧：[TASKS.md](../../TASKS.md) · ブラウザから貢献する方法：[CONTRIBUTING.md](../../CONTRIBUTING.md)。

**GitHub は初めてですか？** [5分でできる初めてのプルリクエスト](../../CONTRIBUTING.md#your-first-pull-request-in-5-minutes-browser-only)（英語）を、ブラウザから直接どうぞ。

**質問がありますか？** [Discussions → Q&A](https://github.com/Potatohh/everyday-claude/discussions/categories/q-a) で聞いてください。基本的すぎる質問はありませんし、Git の知識も不要です。

### コントリビューター

このプロジェクトを改善してくれた皆さん、ありがとうございます：

- [@gardemia-desing](https://github.com/gardemia-desing): README のスペイン語訳
- [@Ryuto-dev](https://github.com/Ryuto-dev): README の日本語訳
- [@alinnagraj1](https://github.com/alinnagraj1): 用語集の「Issue」項目

*最初のプルリクエストがマージされると、ここにあなたの名前が載ります。*

## ライセンス

[MIT](../../LICENSE)。ご自由に利用・共有・改変できます。

これは独立したコミュニティプロジェクトであり、Anthropic とは提携していません。
