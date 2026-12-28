---
title: 変更履歴
---

### 2026/12/29 2.16.60-jp-4

#### 全般

* 不具合修正: 高 DPI 環境でステータスバーの高さが低い問題を修正した。([PR #3769](https://github.com/WinMerge/winmerge/pull/3769))

* x64版WinMergeに付属するコマンドとして、x64版を使用するようにした。([PR #3805](https://github.com/WinMerge/winmerge/pull/3805))

#### ファイル比較

* 不具合修正: 置換ダイアログで「置換対象」の範囲が変更されたときに「置換」ボタンの状態を更新するようにした。([#2445](https://github.com/WinMerge/winmerge/issues/2445), [PR #3815](https://github.com/WinMerge/winmerge/pull/3815))

* 不具合修正: 末尾に空白がある場合のコメントフィルタリングを修正した。([PR #3822](https://github.com/WinMerge/winmerge/pull/3822))

* 不具合修正: 末尾に改行がないコンフリクトファイルを開くと、Mine側の最終行が失われる問題を修正した。([PR #3855](https://github.com/WinMerge/winmerge/pull/3855))

* 不具合修正: 置換処理で `$<n>` がプレーンテキストとして扱われるようにした。([PR #3857](https://github.com/WinMerge/winmerge/pull/3857))

* 不具合修正: 「すべての空白と改行を無視する」設定が期待通りに動作しない問題を修正した。([#3860](https://github.com/WinMerge/winmerge/issues/3860))

* 不具合修正: 設定情報をINIファイルから読み込んでいる場合、かつそのINIファイルをファイル比較ウインドウで開いている際に設定ウインドウ等で設定変更した場合にINIファイルが破損する問題を修正した。([PR #3859](https://github.com/WinMerge/winmerge/pull/3859))

* 不具合修正: 比較対象のファイルと同じ名前になるバックアップファイルで、比較対象のファイルを上書きしないようにした。([PR #3864](https://github.com/WinMerge/winmerge/pull/3864))

* ステータスバーにインライン差異の位置を表示し、F4キーで移動した差異の位置と連動するようにした。([PR #3835](https://github.com/WinMerge/winmerge/pull/3835))

* ダブルクリックで単語を強調表示するようにした。また、検索ウインドウに「すべてマーク」ボタンを追加した。([PR #3706](https://github.com/WinMerge/winmerge/pull/3706), [PR #3826](https://github.com/WinMerge/winmerge/pull/3826))

* 「削除行を斜線表示」オプションを追加した。([PR #3810](https://github.com/WinMerge/winmerge/pull/3810))

* SQLのシンタックスハイライトで、SQL方言を選択できるようにした。([PR #3675](https://github.com/WinMerge/winmerge/pull/3675), [PR #3770](https://github.com/WinMerge/winmerge/pull/3770))

* F# のシンタックスハイライトを改善した。([PR #3803](https://github.com/WinMerge/winmerge/pull/3803))

* 「自動的に最初の差異にスクロールする」オプションが有効の場合、マージ結果ペイン表示時に最初の未解決の差異の位置までスクロールするようにした。([PR #3773](https://github.com/WinMerge/winmerge/pull/3773))

* 空のペインで使用する改行コード形式を、読み込んだファイルに合わせるようにした。([PR #3856](https://github.com/WinMerge/winmerge/pull/3856))

#### テーブル比較

* ヘッダーバーからファイルを開いた場合、テーブルウインドウが表示されないようにした。([PR #3858](https://github.com/WinMerge/winmerge/pull/3858))

#### フォルダー比較

* 不具合修正: フォルダー比較で並び順を変更した際、選択状態が項目に追従しない問題を修正した。([PR #3807](https://github.com/WinMerge/winmerge/pull/3807))

* 不具合修正: プロジェクトファイルの読み込み時に、非表示項目の名前が正しく保持されない問題を修正した。([PR #3818](https://github.com/WinMerge/winmerge/pull/3818))

* 不具合修正: 比較に時間がかかっているウィンドウを閉じる操作をキャンセルした場合の、「今後確認しない」の扱いを修正した。([PR #3824](https://github.com/WinMerge/winmerge/pull/3824))

#### ファイルまたはフォルダーの選択ダイアログ

* 不具合修正: ファイルまたはフォルダーの選択ダイアログを開いたとき、キャプションではなく実際のパスに基づくフォルダーを表示するようにした。([PR #3806](https://github.com/WinMerge/winmerge/pull/3806))

* 不具合修正: URLで指定したファイルの比較に失敗する問題を修正した。([PR #3869](https://github.com/WinMerge/winmerge/pull/3869), [PR #3870](https://github.com/WinMerge/winmerge/pull/3870))

* ウィンドウサイズ調整を簡素化した。([PR #3861](https://github.com/WinMerge/winmerge/pull/3861))

* 比較の種類を切り替えるタブを追加した。([PR #3862](https://github.com/WinMerge/winmerge/pull/3862))

#### パッチ生成

* 「パッチの生成」ダイアログを改善した。([PR #3802](https://github.com/WinMerge/winmerge/pull/3802))

* パッチファイルの生成時に、ファイル比較で使用した比較前処理プラグインと行合わせプラグインの設定を引き継ぐようにした。([PR #3839](https://github.com/WinMerge/winmerge/pull/3839))

#### プラグイン

* 不具合修正: プラグイン選択ウィンドウで、パイプラインに`|`が含まれているときにプラグイン名を選択しても、末尾に追加されない問題を修正した。([PR #3804](https://github.com/WinMerge/winmerge/pull/3804))

* 行合わせ（Aligner）プラグインの種類を追加した。([PR #3777](https://github.com/WinMerge/winmerge/pull/3777))

* AI エディタープラグインに MiniMax M4 の effort 設定を追加した。([PR #3808](https://github.com/WinMerge/winmerge/pull/3808))

* Microsoft Office用プラグインのエラー表示を改善し、Officeの起動失敗時にエラー内容を表示するようにした。また、Officeがインストールされていない場合やショートカットのリンク先が見つからない場合のメッセージを分かりやすくした。([PR #3863](https://github.com/WinMerge/winmerge/pull/3863))

* アクセント記号、空白、大文字・小文字、数字、全角・半角、ひらがな・カタカナの違いを無視するプラグインを追加した。

#### コマンドライン

* 表示フィルターを指定するコマンドラインオプション `-displayfilter` と `-fd` を追加した。([PR #3764](https://github.com/WinMerge/winmerge/pull/3764))

* ログファイル出力用コマンドラインオプション`-log` と `-loglevel` を追加した。([PR #3854](https://github.com/WinMerge/winmerge/pull/3854))

#### 翻訳

* 各種翻訳（日本語、アラビア語、韓国語、イタリア語、ロシア語、ポルトガル語、繁体字中国語、スペイン語、フランス語、ドイツ語、簡体字中国語、トルコ語、ブラジルポルトガル語、ハンガリー語、オランダ語、チェコ語）を更新した。

#### 内部処理

* ShellExtensionをGitサブモジュールにし、ダウンロードURLを更新した。([PR #3775](https://github.com/WinMerge/winmerge/pull/3775))

* Merge7zをGitサブモジュールにした。([PR #3774](https://github.com/WinMerge/winmerge/pull/3774))

* re2c を 4.6.3 に更新した。

### 2026/11/29 2.16.60-jp-3

#### 全般

* 不具合修正: ヘッダーバーのメニュー「フルパスをコピー」や「ファイル名をコピー」で、カスタムキャプションではなく実際のパスを使用するようにした。([PR #3791](https://github.com/WinMerge/winmerge/pull/3791))

* 不具合修正: カスタムキャプションが設定されている場合でも、実際のパスに基づいて「ファイル名をコピー」を使用できるようにした。([PR #3795](https://github.com/WinMerge/winmerge/pull/3795))

* ステータスバーの各ペインの幅を自動調整する機能を追加した。([PR #3753](https://github.com/WinMerge/winmerge/pull/3753))

#### ファイル比較

* 不具合修正: 「次を検索」または「前を検索」を実行したとき、位置ペインの表示が更新されない問題を修正した。([#3744](https://github.com/WinMerge/winmerge/issues/3744))

* 不具合修正: 次のファイルダイアログで「いいえ」と「今後確認しない」を選択すると、Ctrl+F7 および Ctrl+F8 が機能しなくなる問題を修正した。([#3745](https://github.com/WinMerge/winmerge/issues/3745))

* 置換ダイアログのラベルの幅を拡張した。([#3747](https://github.com/WinMerge/winmerge/issues/3747))

* 不具合修正: 「移動」ダイアログでは、ステータスバーに表示される差異番号と同じように、無視された差異を除いた差異番号を使用するようにした。([#3754](https://github.com/WinMerge/winmerge/issues/3754))

* 不具合修正: 「選択されたファイルは一致しています」メッセージボックス表示時、ハングしてしまうことがある問題を修正した。([#3780](https://github.com/WinMerge/winmerge/issues/3780), [PR #3781](https://github.com/WinMerge/winmerge/pull/3781))

* 不具合修正: 最後の行に改行がないファイルにフィルター式を含むプラグインパイプラインを適用した場合、最終行の差異が誤って無視されることがある問題を修正した。([PR #3794](https://github.com/WinMerge/winmerge/pull/3794))

* 不具合修正: 折り返し表示された比較ペインのサイズを変更したとき、テキストが正しく更新されない問題を修正した。([PR #3798](https://github.com/WinMerge/winmerge/pull/3798))

* ステータスバーからシンタックスハイライトの言語を選択できるようにした。([PR #3674](https://github.com/WinMerge/winmerge/pull/3674))

* COBOL（自由形式）のシンタックスハイライトに対応した。([PR #3787](https://github.com/WinMerge/winmerge/pull/3787))

* XML または HTML ファイルで宣言された文字コードが、ファイルの実際のバイト列と整合する場合にのみ、その文字コードを使用するようにした。([PR #3800](https://github.com/WinMerge/winmerge/pull/3800))

* ステータスバーで、コードページ 1200 を UTF-16LE と表示するようにした。([PR #3801](https://github.com/WinMerge/winmerge/pull/3801))

#### ファイルまたはフォルダーの選択ダイアログ

* 不具合修正: 「開く」ビューのパスコンボボックスで、オートコンプリートの初期化中に再びフォーカスを受け取るとクラッシュする問題を修正した。([PR #3749](https://github.com/WinMerge/winmerge/pull/3749))

#### オプションダイアログ

* 不具合修正: [エディター/シンタックス] オプションダイアログで「デフォルト」ボタンが表示されない問題を修正した。([PR #3756](https://github.com/WinMerge/winmerge/pull/3756))

#### アーカイブサポート

* 7-Zip を 26.06 に更新した。

#### マニュアル

* 対応する各言語の未翻訳のマニュアルカタログを追加した。([PR #3740](https://github.com/WinMerge/winmerge/pull/3740))

* マニュアルを独立したサブモジュールに移動した。([PR #3746](https://github.com/WinMerge/winmerge/pull/3746))

#### 内部処理

* 不具合修正: MergeDocDiffSync.cpp でコンパイルエラー C2672 が発生する問題を修正した。([#3793](https://github.com/WinMerge/winmerge/issues/3793))

* ローカライズされた ReadMe ファイルの翻訳状況をバイナリ形式で報告するようにした。([#3785](https://github.com/WinMerge/winmerge/pull/3785))

### 2026/10/27 2.16.60-jp-1

#### 全般

* 最近比較したファイルまたはフォルダーの履歴はWindowsの設定が無効にされていた場合に独自に保持するようにした。([PR #3663](https://github.com/WinMerge/winmerge/pull/3663))

* darkmodelib を 0.77.1 に更新し、ARM64 に対応した。

#### ファイル比較

* 不具合修正: 移動行を含む差異で、行フィルターが適用されない問題を修正した。([#3680](https://github.com/WinMerge/winmerge/issues/3680), [PR #3681](https://github.com/WinMerge/winmerge/pull/3681))

* 不具合修正: 3 方向マージに関する 2 件の問題を修正した。([PR #3671](https://github.com/WinMerge/winmerge/pull/3671))

* 不具合修正: AutoIt の識別子と入れ子になったコメントの構文強調表示を修正した。([PR #3685](https://github.com/WinMerge/winmerge/pull/3685))

* 不具合修正: 出力ペインの高さを変更するとクラッシュする問題を修正した。([#3733](https://github.com/WinMerge/winmerge/issues/3733))

* RTF の構文強調表示に対応した。([PR #3686](https://github.com/WinMerge/winmerge/pull/3686))

* 不具合修正: Markdown の見出しの強調表示が正しく行われないことがある問題を修正した。([PR #3718](https://github.com/WinMerge/winmerge/pull/3718))

* 出力ペインに表示するマージ時のコピー通知を翻訳可能にした。([#2927](https://github.com/WinMerge/winmerge/issues/2927), [PR #3701](https://github.com/WinMerge/winmerge/pull/3701))

#### 画像比較

* 不具合修正: 外部 FreeImage プラグインが存在しているとクラッシュするため読み込みを無効にした。([winimerge/#43](https://github.com/WinMerge/winimerge/issues/43))

* 不具合修正: 画像の貼り付けと元に戻す操作を修正した。([winimerge/#41](https://github.com/WinMerge/winimerge/issues/41))

* FreeImage を 3.19.25 に更新した。

* 画像の差異をコピーする際に、コピー先のキャンバスを拡張するようにした。([winimerge/#42](https://github.com/WinMerge/winimerge/issues/42))

#### ステータスバー

* 不具合修正: ステータスバーの差異数が正しくない問題を修正した。([#3649](https://github.com/WinMerge/winmerge/issues/3649), [PR #3707](https://github.com/WinMerge/winmerge/pull/3707))

* ステータスバーがちらつくのを修正した。

#### ファイルまたはフォルダーの選択ダイアログ

* 最近比較した項目の一覧を折りたたみ可能にした。([PR #3673](https://github.com/WinMerge/winmerge/pull/3673))

* フォルダー比較ビューに、左右それぞれのファイル名、フォルダー名、拡張子の列を追加した。([PR #3682](https://github.com/WinMerge/winmerge/pull/3682))

#### フォルダー比較

* フォルダー比較ビューに、左右それぞれのファイル名、フォルダー名、拡張子の列を追加した。([PR #3682](https://github.com/WinMerge/winmerge/pull/3682))

#### アーカイブサポート

* 7-Zip を 26.05 に更新した。

#### プラグイン

* MiniMax の既定のプリセットを M3.1 Flash にした。([PR #3709](https://github.com/WinMerge/winmerge/pull/3709))

#### インストーラー

* 不具合修正: Inno Setup 5 の翻訳を統一し、インドネシア語版インストーラーのパスを修正した。([#3737](https://github.com/WinMerge/winmerge/issues/3737))

### 2026/09/29 2.16.58-jp-4

#### 全般

* テキスト、画像、Web ページ、バイナリ比較ウインドウのスプリッターの位置を記憶して復元するオプションを追加した。([ウインドウ]→[スプリッターの位置を保持]メニュー)([PR #3611](https://github.com/WinMerge/winmerge/pull/3611))

#### 外観

* アクティブなウィンドウに応じてツールバーの内容を変えるようにした。([PR #3631](https://github.com/WinMerge/winmerge/pull/3631))

#### ファイル比較

* 不具合修正: 表示フィルターによってできた隙間をまたぐカーソル移動を改善した。([#3601](https://github.com/WinMerge/winmerge/issues/3601), [PR #3622](https://github.com/WinMerge/winmerge/pull/3622))

* 不具合修正: ファイル比較のステータスバーが初期表示されないことがある問題を修正した。([PR #3644](https://github.com/WinMerge/winmerge/pull/3644))

* 不具合修正: 3方向ファイル比較のコンテキストメニューの「右にコピー」のキーボードショートカット表示が正しくないのを修正した。([#3645](https://github.com/WinMerge/winmerge/issues/3645))

* 不具合修正: アンドゥ操作でクラッシュする可能性があるのを修正した。([PR #3646](https://github.com/WinMerge/winmerge/pull/3646))

* 不具合修正: 3方向ファイル比較でペインを入れ替えた後にアンドゥ操作ができない問題を修正した。([PR #3647](https://github.com/WinMerge/winmerge/pull/3647))

* 不具合修正: 「コメントの違いを無視する」と「空行を無視する」オプションが有効の場合、改行なしの1文字同士の比較で差異があるにもかかわらず一致と表示されてしまう問題を修正した。([PR #3651](https://github.com/WinMerge/winmerge/pull/3651))

* ブックマークを設置したとき、ブックマークアイコンが見えるようにマージンを自動表示するようにした。

#### 画像比較

* 画像比較ウインドウのスプリッターの位置を記憶できるようにした。([PR #3593](https://github.com/WinMerge/winmerge/pull/3593))

#### アーカイブサポート

* 不具合修正: 一時的なアーカイブ設定の復元後にアーカイブ形式が誤って判定される問題を修正した。([#3633](https://github.com/WinMerge/winmerge/issues/3633))

* 7-Zip を 26.03 に更新した。([PR #3613](https://github.com/WinMerge/winmerge/pull/3613))

#### プラグイン

* SelectLines プラグインに、`-F` オプションによる文字列のリテラル検索を追加した。([#3500](https://github.com/WinMerge/winmerge/issues/3500), [PR #3598](https://github.com/WinMerge/winmerge/pull/3598))

### 2026/08/29 2.16.58-jp-3

#### 外観

* 不具合修正: 高 DPI 時のツールバーアイコン間隔が狭すぎる問題を修正した。

* ツールバーおよびマージンのアイコンを BMP から PNG に変更した。([PR #3510](https://github.com/WinMerge/winmerge/pull/3510))

* メニューバーにMDI ウィンドウのコントロール(最小化／最大化／閉じる)を常に表示するか常に非表示にするコンテキストメニューを追加した。([#3511](https://github.com/WinMerge/winmerge/issues/3511))

#### ファイル比較

* 不具合修正: 表示行フィルタ適用時、単語単位の差異表示が正しく行われないことがある問題を修正した。([#3535](https://github.com/WinMerge/winmerge/issues/3535))

* 不具合修正: 単語選択後のShift+Ctrl+左/右の選択ができないことがある問題を修正した。([#3521](https://github.com/WinMerge/winmerge/issues/3521))

* 表示行フィルタ適用時の表示速度を改善した。([PR #3517](https://github.com/WinMerge/winmerge/pull/3517))

* 画像比較時の画像読み込みで WIC デコーダーを優先するオプションを追加した。([PR #3537](https://github.com/WinMerge/winmerge/pull/3537))

#### フォルダー比較

* 不具合修正: 比較中にソートしても安全な列であれば比較中にソートできるようにした。([#3579](https://github.com/WinMerge/winmerge/issues/3579))([PR #3581](https://github.com/WinMerge/winmerge/pull/3581))

#### フィルター式

* 不具合修正: `none`と`+` での文字列連結で結果が`none`にならないようにした。([#3550](https://github.com/WinMerge/winmerge/issues/3550))

* 不具合修正: contains 演算子で大文字小文字のみの違いがある文字列を検索できないことがある問題を修正した。([#3586](https://github.com/WinMerge/winmerge/issues/3586))

#### マージモード

* マージモードインジケーターをクリック可能にし、幅を縮小した。([PR #3529](https://github.com/WinMerge/winmerge/pull/3529))

#### アーカイブサポート

* 不具合修正: ZIPファイル内のフォルダーが比較できない問題を修正した。([#3588](https://github.com/WinMerge/winmerge/issues/3588))

#### プラグイン

* 不具合修正: `BUFFER_PACK_UNPACK` プラグインの出力で最後のバイトが失われるオフバイワンバグを修正した。

* ステータスバーにプラグイン選択ボタンを追加した。([PR #3518](https://github.com/WinMerge/winmerge/pull/3518))

* メニューからパイプラインにプラグインを追加できるようにした。([PR #3523](https://github.com/WinMerge/winmerge/pull/3523))

* プラグインパイプラインにフィルター式を追加した。([PR #3530](https://github.com/WinMerge/winmerge/pull/3530))([PR #3540](https://github.com/WinMerge/winmerge/pull/3540))

* AI プラグインに MiniMax プロバイダーのサポートを追加した。([PR #3499](https://github.com/WinMerge/winmerge/pull/3499))

* AI プラグイン: ローカル LLM とOpenAI互換APIサポートを追加([PR #3589](https://github.com/WinMerge/winmerge/pull/3589))

### 2026/07/29 2.16.58-jp-1

#### 全般

* 不具合修正: ファイルマッピングに失敗した場合に、誤ってクラッシュとして扱われることがある問題を修正した。([#3412](https://github.com/WinMerge/winmerge/issues/3412))

* クラッシュログのスタックトレースにモジュール相対オフセットを追加した。

#### ファイル比較

* 不具合修正: ファイルが一定のしきい値を超えて外部から変更された場合にクラッシュ (Access Violation) する問題を修正した。([#3456](https://github.com/WinMerge/winmerge/issues/3456))
  ([PR #3457](https://github.com/WinMerge/winmerge/pull/3457))

* 不具合修正: 3方向マージモードで変更をコピーした後、ペインの一部が黒い背景に黒い文字で表示されることがある問題を修正した。([#3468](https://github.com/WinMerge/winmerge/issues/3468), [#3469](https://github.com/WinMerge/winmerge/issues/3469))

#### フォルダー比較

* 不具合修正: アーカイブとフォルダーの比較で、誤った比較元が選択される問題を修正した。([#3449](https://github.com/WinMerge/winmerge/issues/3449))
  ([PR #3458](https://github.com/WinMerge/winmerge/pull/3458))

* 不具合修正: イメージリスト初期化時の HICON リソースリークを修正した。

#### ファイルまたはフォルダーの選択ダイアログ

* 不具合修正: 共通ファイルダイアログの作成時に発生した例外を適切に処理するようにした。([#3462](https://github.com/WinMerge/winmerge/issues/3462))
  ([PR #3464](https://github.com/WinMerge/winmerge/pull/3464))

* 不具合修正: 3方向比較で MRU (最近使用した項目) が正しく処理されない問題を修正した。([#3452](https://github.com/WinMerge/winmerge/issues/3452))

#### ファイル比較レポート

* 複数のファイル比較結果から 1 つの HTML レポートを生成できるようにした。([PR #3450](https://github.com/WinMerge/winmerge/pull/3450))

#### パッチ生成

* パッチ生成ダイアログに、チェックボックス付きのファイル一覧を追加した。([PR #3470](https://github.com/WinMerge/winmerge/pull/3470))

#### アーカイブ生成

* 比較結果をアーカイブとして作成できるようにした。([PR #3483](https://github.com/WinMerge/winmerge/pull/3483))

#### アーカイブサポート

* 7-Zip を 26.02 に更新した。

#### コマンドライン

* シングルインスタンスグループ用の `/g` コマンドラインオプションを追加した。([PR #3472](https://github.com/WinMerge/winmerge/pull/3472))


### 2026/06/29 2.16.56-jp-4

#### ファイル比較

* 不具合修正: 編集後にステータスバーの行番号・列番号が正しく表示されないことがある問題を修正した。

* 不具合修正: 報告されたマージ操作時のクラッシュを回避する修正をした。（未再現）([#3402](https://github.com/WinMerge/winmerge/issues/3402))

#### フォルダー比較

* 不具合修正: ファイル名変更中に[マージ]→[削除]メニューを実行するとクラッシュすることがある問題を修正した。([#3411](https://github.com/WinMerge/winmerge/issues/3411))

#### アーカイブサポート

* 不具合修正: RAR4形式ファイルのファイル比較時に不要なエラーメッセージボックスが表示される問題を修正した。([#3392](https://github.com/WinMerge/winmerge/issues/3392))

#### プロジェクトファイル

* プラグイン引数を含む他所から提供されたプロジェクトファイルを開く際、外部コマンドが実行される可能性があるため、警告メッセージを表示するようにした。([#3396](https://github.com/WinMerge/winmerge/issues/3396))
 ([PR #3397](https://github.com/WinMerge/winmerge/issues/3397))

#### クラッシュ検知

* 不具合修正: クラッシュ検知が敏感すぎて無視しようとしている例外も検知してしまっていたのを修正した。

* クラッシュログのスタックトレースを解析しやすいようにモジュール内相対アドレスも出力するようにした。

### 2026/05/29 2.16.56-jp-3

#### ファイル比較

* 不具合修正: 選択範囲が単語差分の途中で終わる場合にコピーが正しく行われない問題を修正した。[(PR #3358)](https://github.com/WinMerge/winmerge/pull/3358)

* 不具合修正: 検索・置換で非表示の行をスキップするようにした。

* 不具合修正: ワードラップモードで行番号を切り替えた際のテキストのずれや再描画の乱れを修正した。

* 不具合修正: 移動ブロック検出が有効な場合に3ペイン差分でクラッシュする問題を修正した。

* 不具合修正: 同期ポイント設置後、別ファイルをドラッグして再比較すると、左右の表示位置がずれることがある問題を修正した。

* ファイル比較ウインドウにも表示フィルターを追加した。(Ctrl+Shift+Lで表示できます) [(PR #3374)](https://github.com/WinMerge/winmerge/pull/3374)

#### フォルダー比較

* 不具合修正: 更新後にツリーの展開状態と UI の状態を保持するようにした。([#3366](https://github.com/WinMerge/winmerge/issues/3366), [PR #3369](https://github.com/WinMerge/winmerge/pull/3369))

* 不具合修正: `C:` のようなドライブ相対パスを `C:\` に変換しないようにした。[(PR #3373)](https://github.com/WinMerge/winmerge/pull/3373)

* 不具合修正: 左側または右側のみのファイルを表示する際に「右側のみのファイル」が表示されない問題を修正した。([#3378](https://github.com/WinMerge/winmerge/issues/3378))

#### 画像比較

* 不具合修正: 画像比較でセッション間に「点滅」切り替えの状態が記憶されない問題を修正した。([#3368](https://github.com/WinMerge/winmerge/issues/3368))

* 不具合修正: WebP形式等のファイルが開けなくなった問題を修正した。

#### ファイルまたはフォルダの選択ウインドウ

* 参照ボタンのドロップダウンメニューでクリップボード履歴を選択できるようにした。[(PR #3352)](https://github.com/WinMerge/winmerge/pull/3352)

#### プラグイン

* 不具合修正: プラグインの編集ダイアログで「展開後のファイル拡張子」の値が表示されない問題を修正した。

* clip:// URLハンドラーを追加した。[(PR #3352)](https://github.com/WinMerge/winmerge/pull/3352)

#### アーカイブサポート

* 7-Zip を 26.01 に更新した。

### 2026/04/29 2.16.56-jp-1

#### 全般

* ヘッダーバーに無効なパスを入力した際にエラーメッセージを表示するようにした。[(PR #3322)](https://github.com/WinMerge/winmerge/pull/3322)

* ヘッダーバーのメニューに最近使用した項目およびクリップボード履歴を追加した。[(PR #3330)](https://github.com/WinMerge/winmerge/pull/3330)

#### フォルダー比較

* [形式を指定して比較]メニューに[アーカイブ]を追加した。[(PR #3320)](https://github.com/WinMerge/winmerge/pull/3320)

* リファクタリング：オープンパラメータを統一し、再帰処理を OpenFolderParams に移動した。[(PR #3326)](https://github.com/WinMerge/winmerge/pull/3326)

* コードページフィルタ UI と HasBOM フィールド対応を追加した。[(PR #3318)](https://github.com/WinMerge/winmerge/pull/3318)

#### アーカイブサポート

* アーカイブ検出に 7-Zip IsArc API を使用し、フォーマット推定ロジックをリファクタリングした。[(PR #3323)](https://github.com/WinMerge/winmerge/pull/3323)

* アーカイブ検出よりも明示的に選択されたプラグインを優先するよう変更した。[(PR #3324)](https://github.com/WinMerge/winmerge/pull/3324)

### 2026/03/29 2.16.54-jp-4

#### ファイル比較

* 不具合修正: Alt+マウスドラッグで矩形選択すると、メニューがアクティブになってしまう問題を修正した。[(PR #3254)](https://github.com/WinMerge/winmerge/pull/3254)

* 不具合修正: 1つのファイルのみを指定する自己比較実行時、履歴に登録されない問題を修正した。[(PR #3266)](https://github.com/WinMerge/winmerge/pull/3266)

#### 画像比較

* 不具合修正: 画像比較ウインドウを閉じる際にクラッシュすることがある問題を修正した。 [(PR #3255)](https://github.com/WinMerge/winmerge/pull/3255)

* ワイプ機能を高速化した。[(winimerge/PR #33)](https://github.com/WinMerge/winimerge/pull/33)(PRをいただきました。ありがとうございます。)

#### フォルダー比較

* 不具合修正: 表示フィルターでスキップされた項目を正しくフィルターできない問題を修正した。[(PR #3267)](https://github.com/WinMerge/winmerge/pull/3267)

* フィルター式で大文字小文字の違いを無視しない文字列比較を指示するディレクティブ @cs を追加した。(例: @cs Name = "file1.txt") [(PR #3253)](https://github.com/WinMerge/winmerge/pull/3253)

* ヘッダー部のコンテキストメニューに[この列でフィルター]メニュー項目を追加した。[(PR #3268)](https://github.com/WinMerge/winmerge/pull/3268)[(PR #3284)](https://github.com/WinMerge/winmerge/pull/3284)

#### プラグイン

* .class ファイルを Javaのソースコードにデコンパイルするプラグイン DecompileJVM を追加した。[(PR #3167)](https://github.com/WinMerge/winmerge/pull/3167) (PRをいただきました。ありがとうございます。)


### 2026/03/01 2.16.54-jp-3

#### 一般

* クラッシュ発生時、次回起動時にその旨を出力ペインで通知するようにした。[(PR #3167)](https://github.com/WinMerge/winmerge/issues/3167)

#### 外観

* 不具合修正: ダークモード時に WinMerge 起動直後、背景が一瞬白く表示される問題を修正した。[(#3210)](https://github.com/WinMerge/winmerge/issues/3210)

#### ファイル比較

* IME 再変換機能に対応した。[(PR #3214)](https://github.com/WinMerge/winmerge/pull/3214)

#### フォルダー比較

* 不具合修正: 「すべてのサブフォルダーを展開」が有効でも、名前変更／移動検出が有効な場合にフォルダーが展開されない問題を修正した。

* 不具合修正: 「名前変更された項目を 1 つの項目に統合」が有効な場合に、再比較（F5）中に誤った結果が表示されたりクラッシュしたりする問題を修正した。

* 不具合修正: 名前変更／移動検出が有効な状態で、フォルダー比較のコンテキストメニューから「選択項目を更新」を実行すると、比較結果が 0 件と表示される問題を修正した。

* 不具合修正: ファイル比較でリネームしたファイルを保存しても、フォルダー比較ウィンドウが更新されない問題を修正した。

* 不具合修正: 3 方向フォルダー比較において、名前変更／移動項目に対して誤ったファイル比較が開かれる問題を修正した。

* 不具合修正: フォルダー比較の実行中は並び替えを行わないようにした。

* 不具合修正: ダブルクリック時に、開かれたファイル比較ウィンドウの移動ダイアログが表示されることがある問題を修正した。

* 不具合修正: 統合されたリネーム項目で拡張子が異なる場合に、それぞれの拡張子を表示するようにした。

* 不具合修正: 列の設定ウィンドウで列の追加・削除を行った後、不要なアニメーションが発生しないようにして表示を高速化した。

* e:/e!: フィルタープレフィックスを追加した。[(PR #3205)](https://github.com/WinMerge/winmerge/pull/3205)

* replaceWithList および regexReplaceWithList フィルター関数を追加した。[(PR #3213)](https://github.com/WinMerge/winmerge/pull/3213)

* 名前変更／移動検出キーに「置換リスト」メニューを追加した。[(PR #3215)](https://github.com/WinMerge/winmerge/pull/3215)

* フィルター関数の replace および replaceWithList で、大文字と小文字を区別しないようにした。[(PR #3222)](https://github.com/WinMerge/winmerge/pull/3222)

#### オプションダイアログ

* 不具合修正: テキストボックスのサイズ変更要求に対応した。[(#3163)](https://github.com/WinMerge/winmerge/issues/3163)

* 「名前変更項目を 1 つの項目にマージする」機能を、移動項目にも適用できるようにした。[(PR #3181)](https://github.com/WinMerge/winmerge/pull/3181)

#### プラグイン

* 不具合修正: Replace プラグインで、置換後の文字列に空文字列を指定できない問題を修正した。

* 不具合修正: プラグイン引数（${1}, ${2}, …）が正しく置換されない問題を修正した。

* .po、.pot ファイル用プラグイン PrettifyPO、ValidatePO を追加した。[(PR #3190)](https://github.com/WinMerge/winmerge/pull/3190)

* CompareMSExcelFiles プラグイン: 設定ウィンドウに「ファイル名にシート番号を含める」を追加し、チェックを外した場合はファイル名の先頭にシート番号を挿入しないようにした（「ワークブックの情報を複数ファイルに展開する」が有効な場合）。[(#3212)](https://github.com/WinMerge/winmerge/issues/3212)

#### アーカイブサポート

* 7-Zip をバージョン 26.00 に更新した。

### 2026/01/29 2.16.54-jp-1

#### 全般

* 不具合修正: キリル文字のショートカットがメインメニューのキーボードショートカットで動作しない問題を修正

* 不具合修正: 1つのプロジェクトファイルを開くとJumpListに2件登録されてしまう問題を修正 [(#2990)](https://github.com/WinMerge/winmerge/issues/2990)

* expat をバージョン 2.7.3 に更新

#### フォルダ比較

* 不具合修正: 比較中にファイルを移動した際、予期せずファイルが閉じられる問題を修正した。[(PR #3088)](https://github.com/WinMerge/winmerge/issues/3088)

* フォルダー比較に表示フィルターを追加 [(PR #3106)](https://github.com/WinMerge/winmerge/pull/3106)

* フォルダー統計用のフィルター属性とヘルパーメニューを追加 [(PR #3111)](https://github.com/WinMerge/winmerge/pull/3111)

* 範囲の包含／非包含を明示的に判定する isWithin() および inRange() を追加 [(PR #3124)](https://github.com/WinMerge/winmerge/pull/3124)

* フィルター式に logInfo / logWarn / logError 関数を追加 ([(PR #3131)](https://github.com/WinMerge/winmerge/pull/3131)

* 新しいフィルター式関数を追加 (if, ifEach, choose, chooseEach, andEach, orEach, notEach) [(PR #3132)](https://github.com/WinMerge/winmerge/pull/3132)

* フィルターに BaseName / IsFolder および新しい文字列変換関数を追加 [(PR #3146)](https://github.com/WinMerge/winmerge/pull/3146)

* フォルダー比較用の実験的な名前変更/移動検出のカスタマイズ機能を追加 [(PR #3126)](https://github.com/WinMerge/winmerge/pull/3126)

#### オプションダイアログ

* オプションダイアログの高さと「既定値」ボタンの位置を調整

#### シェルエクステンション

* 不具合修正: パスがバックスラッシュで終わる場合に Add-AppxPackage が失敗する問題を修正 [(#3145)](https://github.com/WinMerge/winmerge/pull/3145)

#### インストーラー

* インストーラーパッケージからビルド時ツール (lemon.exe, re2c.exe) を削除

#### プラグイン

* CompareMSExcelFiles: Excel 数式内の改行をスペースに置換 [(PR #3028)](https://github.com/WinMerge/winmerge/pull/3028)(PRをいただきました。ありがとうございます。)

