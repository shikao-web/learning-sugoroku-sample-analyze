# learning-sugoroku-sample-analyze

## 1. 環境構築手順（Windows | PowerShell）
1. 適当なディレクトリで以下のコマンドを実行する。
```bash
git clone https://github.com/shikao-web/learning-sugoroku-sample-analyze
cd ./learning-sugoroku-sample-analyze
```

2. 以下のコマンドで仮想環境を作成する
```bash
py -3.12 -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\.venv\Scripts\activate.ps1
```
3. 以下のコマンドを実行し、必要なライブラリをインストールする
```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```
4. hello.pyを実行して動作確認する

## 2. 実行方法（Windows | PowerShell）

依存関係を入れたあと、このリポジトリのルートで実行します。

```powershell
$env:DATABASE_PATH = ".\data\sugoroku.sqlite3"
.\.venv\Scripts\python.exe -m uvicorn src.main:app --host 127.0.0.1 --port 8000
```

ブラウザーで `http://127.0.0.1:8000/scores` を開くと、ゲームで登録されたプレイヤーを選んでスコア推移を表示できます。SQLite のテーブルは初回アクセス時に作られます。別の環境にスコア履歴も移す場合は、サーバーを停止してから SQLite ファイルをコピーし、移動先の `DATABASE_PATH` を設定してください。

Unity から接続する間は、分析サーバーを起動したままにしてください。

## 3. 実行方法（macOS | Terminal）

依存関係を入れたあと、このリポジトリのルートで実行します。

```bash
export DATABASE_PATH="./data/sugoroku.sqlite3"
source .venv/bin/activate
python -m uvicorn src.main:app --host 127.0.0.1 --port 8000
```

ブラウザーで `http://127.0.0.1:8000/scores` を開くと、ゲームで登録されたプレイヤーを選んでスコア推移を表示できます。SQLite のテーブルは初回アクセス時に作られます。別の環境にスコア履歴も移す場合は、サーバーを停止してから SQLite ファイルをコピーし、移動先の `DATABASE_PATH` を設定してください。

Unity から接続する間は、分析サーバーを起動したままにしてください。
