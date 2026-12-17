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

4. `.env.example`ファイルをコピーしてファイル名を`.env`とし、sqlite3のデータベースパスを設定する。

5. hello.pyを実行して動作確認する


## 2. 実行方法
1. ターミナルで以下のコマンドを実行する
```bash
uvicorn src.main:app --reload
```

2. 表示されたURLにブラウザでアクセスする

3. Unity側のログを取得する際はこのサーバーアプリケーションが動いたままの状態にする
