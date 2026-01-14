# google-photos-json-cleaner

Google Photos を Google Takeout で一括ダウンロードした際に生成される  
**不要な JSON メタデータファイルを削除する Python スクリプト**です。

Google フォトのエクスポートでは、写真・動画ファイルごとに  
対応する `.json` メタデータファイルが大量に作成されます。  
本ツールは、それらの JSON ファイルのみを一括で削除します。

---

## 特徴

- Google Photos Takeout 専用のクリーンアップ用途
- 指定ディレクトリ配下を再帰的に探索
- 拡張子 `.json` のファイルを一括削除
- 削除したファイルの一覧を表示
- 標準ライブラリのみ使用（追加依存なし）

---

## 動作環境

- Python 3.7 以上
- Windows / macOS / Linux

---

## 使い方

### 1. リポジトリを clone

```bash
git clone git@github.com:hirolisberger/google-photos-json-cleaner.git
cd google-photos-json-cleaner
```

### 2. フォルダ構成例
```
GooglePhotos/
├─ Album1/
│  ├─ IMG_0001.jpg
│  ├─ IMG_0001.jpg.json
│  └─ IMG_0002.png.json
├─ Album2/
│  └─ video.mp4.json
```
### 3. スクリプトを実行
```bash
python main.py
```
デフォルトでは GooglePhotos ディレクトリ配下のすべての .json ファイルを削除します。
