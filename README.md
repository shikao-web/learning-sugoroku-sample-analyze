# learning-sugoroku-sample-analyze

## 学習すごろくのスコア分析

依存関係を入れたあと、このリポジトリのルートで実行します。

```powershell
$env:DATABASE_PATH = ".\data\sugoroku.sqlite3"
.\.venv\Scripts\python.exe -m uvicorn src.main:app --host 127.0.0.1 --port 8000
```

ブラウザーで `http://127.0.0.1:8000/scores` を開くと、ゲームで登録されたプレイヤーを選んでスコア推移を表示できます。SQLite のテーブルは初回アクセス時に作られます。別の環境にスコア履歴も移す場合は、サーバーを停止してから SQLite ファイルをコピーし、移動先の `DATABASE_PATH` を設定してください。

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


## 2. 実行方法
1. ターミナルで以下のコマンドを実行する
```bash
uvicorn src.main:app --reload
```

2. 表示されたURLにブラウザでアクセスする

3. Unity側のログを取得する際はこのサーバーアプリケーションが動いたままの状態にする
