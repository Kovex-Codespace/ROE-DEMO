# roe-demo

Real Omni Engine の公式デモプロジェクト。3Dと2DとOmni Scriptを全部使った、
小さくて遊べる証明ゲームです。プレイヤーを動かして、6本のピンを全部倒すとWIN。

エンジン本体: https://github.com/Kovex-Codespace/Real-Omni-Engine

## 遊び方

- W / S: 前へ / 後ろへ
- A / D: 回る
- Space: 押した・離したを記録する
- R: 最初の場所に戻る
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

ビルド先ごとの正直な状態（2026-12-29時点）:

- Linux: 確認済み
- Windows / Mac: 組み立て証明の仕組みはあるが、このデモでの実行は未確認
- Android / Web: 骨組み。完成した配布物や画面表示はまだ
- iPhone / iPad: Xcodeプロジェクト生成のみ。署名は作った人の仕事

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
`remainder of ... divided by`、`position of`、`move ... to x, y, z`、
`turn ... by degrees`、`push ... forward by`、`distance from ... to`、
`find`、`group`、`children`、`make ... visible / invisible`、
`play animation ... on`、`play sound`、`create ... at`、`log` と文字列の
埋め込み、`Game.score`（場面全体の共有）、`ScoreText.text =`、
キー入力（is down / is pressed / is released）、`time passed`、`nothing`、
`wait 1 second`。

## 正直な限界

- スクリプトの変換と、生成されたC++の組み立ては確認済み。
  実画面で遊んで星やWINが出るところ、実スピーカーの音は未確認。
- `wait` は今は記録だけで、実際に止まらない。
- `import` は記録されるだけで、まだ中身は合流しない。
  だから `bonus.omni` の値は使っていない。
- 文字は英数字と記号だけ。日本語の文字表示はまだ。
- 2Dの絵は常に3Dの上に描かれる。
