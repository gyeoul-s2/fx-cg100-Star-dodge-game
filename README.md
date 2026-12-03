
# CASIO fx-CG 100 Dodge Game
[English](#casio-fx-cg-100-dodge-game) | [日本語](#casio-fx-cg-100-避けゲーム)

A lightweight Python arcade game for the **CASIO fx-CG 100** graphing calculator.

Dodge falling obstacles, survive as long as possible, and beat your high score!

No external libraries or additional software are required.

## Features

- **Simple controls** - Move left and right using the arrow keys.
- **Dynamic difficulty** - Obstacles become more frequent and faster as your score increases.
- **Targeted obstacles** - Staying in one position for too long can attract obstacles.
- **High score** - Keep track of your best score during the current session.
- **Quick retry** - Press the OK button to restart after Game Over.
- **Lightweight** - Designed to use minimal code and no external dependencies.

## Compatibility

| Calculator | Compatibility |
|---|---|
| CASIO fx-CG 100 | Supported |
| Other CASIO models | May require modifications |

This game was developed and tested for the CASIO fx-CG 100.

Other models may use different key codes or may not support all the same Python functions.

### Adapting to other models

1. Run `keycode_tester.py` on your calculator.
2. Press the buttons you want to use.
3. Check their displayed key codes.
4. Update the key codes in `dodge_game.py`.

Note: Some older models may not support `getkey()` or the same `casioplot` functions. These models may require additional modifications.

## Controls

| Action | Key |
|---|---|
| Move left | Left Arrow |
| Move right | Right Arrow |
| Retry | OK |

## Installation

1. Download `dodge_game.py` from this repository.
2. Transfer the file to your CASIO fx-CG 100.
3. Open the Python application on your calculator.
4. Select `dodge_game.py` and run it.
5. Start dodging!

To check button key codes, transfer and run `keycode_tester.py` instead.

## Files

| File | Description |
|---|---|
| `dodge_game.py` | Main dodge game |
| `keycode_tester.py` | Button key-code tester |

## Technical Notes

- Written in Python for the CASIO calculator environment.
- Uses the built-in `casioplot` module for graphics and keyboard input.
- Uses Python's built-in `random` module.
- The high score is stored only while the program is running. It is reset when the program is restarted.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

# CASIO fx-CG 100 避けゲーム

**CASIO fx-CG 100** 向けに作成した、軽量なPython製アーケードゲームです。

上から降ってくる障害物を避けながら、できるだけ長く生き残り、ハイスコアを目指しましょう！

外部ライブラリや追加ソフトウェアは必要ありません。

## 特徴

- **シンプルな操作** - 矢印キーで左右に移動。
- **難易度の変化** - スコアに応じて障害物の出現頻度と落下速度が上昇。
- **狙い撃ち障害物** - 同じ場所に長時間とどまると、その位置に障害物が出現。
- **ハイスコア** - プログラム実行中の最高スコアを記録。
- **簡単リトライ** - GAME OVER後にOKボタンで再スタート。
- **軽量設計** - 少ないコードと外部依存のない構成。

## 対応機種

| 電卓 | 対応状況 |
|---|---|
| CASIO fx-CG 100 | 対応 |
| その他のCASIO電卓 | 一部変更が必要な場合あり |

本ゲームはCASIO fx-CG 100向けに開発・動作確認されています。

他の機種ではキーコードや利用可能なPython関数が異なる場合があります。

### 他機種への対応方法

1. `keycode_tester.py` を電卓で実行。
2. 使用したいボタンを押す。
3. 表示されたキーコードを確認。
4. `dodge_game.py` 内のキーコードを書き換える。

注意：一部の旧機種では `getkey()` や同じ `casioplot` 関数が利用できない場合があります。その場合は追加の変更が必要です。

## 操作方法

| 操作 | ボタン |
|---|---|
| 左に移動 | 左矢印 |
| 右に移動 | 右矢印 |
| リトライ | OK |

## インストール方法

1. このリポジトリから `dodge_game.py` をダウンロード。
2. CASIO fx-CG 100にファイルを転送。
3. 電卓のPythonアプリを開く。
4. `dodge_game.py` を選択して実行。
5. ゲームスタート！

キーコードを確認する場合は、代わりに `keycode_tester.py` を転送して実行してください。

## ファイル一覧

| ファイル | 説明 |
|---|---|
| `dodge_game.py` | メインゲーム |
| `keycode_tester.py` | ボタンのキーコード確認用プログラム |

## 技術情報

- CASIO電卓環境向けのPythonで作成。
- 描画とキー入力に標準搭載の `casioplot` モジュールを使用。
- Python標準の `random` モジュールを使用。
- ハイスコアはプログラム実行中のみ保持され、再起動するとリセットされます。

## ライセンス

本プロジェクトはMIT Licenseのもとで公開されています。詳細は [LICENSE](LICENSE) を確認してください。
