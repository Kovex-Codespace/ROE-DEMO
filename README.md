# roe-demo

Real Omni Engine の公式デモプロジェクト。3Dと2DとOmni Scriptを全部使った、
小さくて遊べる証明ゲームです。プレイヤーを動かして、6本のピンを全部倒すとWIN。

エンジン本体: https://github.com/Kovex-Codespace/Real-Omni-Engine

## 遊び方

- WASD: 移動（エンジンのPlay入力。スクリプトはスコア・星・ドア・音・イベント担当）
- Space: ジャンプ（押した・離したはスクリプトにも記録される）
- R: 最初からやり直す（Webプレイヤー。エディタでは止めて再生し直す）
- ピンにぶつかって倒す。3本倒すと星が出る。6本でWIN

## 最初に1回だけ

絵と音は生成物なので、最初に作ります（Python標準ライブラリだけ）。

```
python3 tools/make_assets.py
```

`Assets/star1.png` から `star4.png` と `Assets/hit.wav` ができます。

## 開く・組み立てる

エンジンのエディタでこのフォルダを開くか、コマンドで:

```
roe script check Scripts/game.omni
roe check Scenes/Main.rsc --project .
roe run Scenes/Main.rsc --project .
```

Web書き出し（遊べる形。物理・スクリプト・入力が動く）:

```
roe build --target web --project .
```

生成されたフォルダの説明どおりに組み立てると、サーバー配信も、
`node pack-single.mjs` で単一の `game.html` 1枚にもできます。
Webの音は無音です。

ビルド先ごとの正直な状態（2027-01-02時点）:

- Linux / Windows / Mac: 配布形（実行可能一式＋tar.gz/zip）まで生成できる。
  署名は無しで、Windowsの警告やMacのGatekeeperは出る。
  このデモの実Windows/Mac画面は未確認
- Web: 遊べる書き出しと単一HTML化の仕組みあり。
  このデモを実ブラウザで遊んだ確認はまだ
- Android: 試験導入できるデバッグAPKの経路まで。画面は未配線で、
  導入できる殻であって遊べるゲームではない
- iPhone / iPad: 生成のみ。署名はXcodeで開発者のApple IDが要る

## 使っている機能

3D: 床・壁・ドア、プレイヤー、ピン6本、物理、当たり判定。
2D: ScoreTextの文字、星の絵、パラパラアニメーション（4コマ）。
音: ピンに当たると `hit.wav`。

Omni Script (`Scripts/game.omni`) で使っている物:
`show`、`fixed`、色、リストと `item 1 in`、`values of`、`kind` と継承、
`import`、`do` と `return`、`on start` / `on update` / `on hit other` /
`on leave other`、`send ... with` と `on hurt(amount)`、`if` / `else if` /
`else`、`when` / `else`、言葉の条件（is / is not / is above / or more /
or less / and / not）、`for each`、`repeat`、`repeat 3 times`、
`stop repeating`、`skip this time`、`add ... to`、`take ... from`、
`remainder of ... divided by`、`position of`、`move Door to x, y, z`、
`turn Door by degrees`、`push Door forward by`、`distance from ... to`、
`find`、`group`、`children`、`make ... visible / invisible`、
`play animation ... on`、`play sound`、`create ... at`、`log` と文字列の
埋め込み、`Game.score`（場面全体の共有）、`ScoreText.text =`、
キー入力（is down / is pressed / is released）、`time passed`、`nothing`、
`wait 1 second`。

## 正直な限界

- スクリプトの変換、生成されたC++の組み立て、Play経路で
  Dキー移動→ピン6本→星→WINまで通る事は確認済み（2027-01-02）。
  実画面・実ブラウザで遊んで星やWINが出るところ、実スピーカーの音は未確認。
- 移動はエンジンのPlay入力が担当する。スクリプトでもプレイヤーを
  押すと二重駆動になって斜めに壁へ突っ込むので、スクリプトは
  スコア・星・ドア・音・イベントだけを担当する形にした。
- Rキーはスクリプトに届かない。再開はWebプレイヤー側の仕事。
- `wait` は今は記録だけで、実際に止まらない。
- `import` は記録されるだけで、まだ中身は合流しない。
  だから `bonus.omni` の値は使っていない。
- 文字は英数字と記号だけ。日本語の文字表示はまだ。
- 2Dの絵は常に3Dの上に描かれる。
