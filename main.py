"""
Google Photos Takeout で生成される不要な JSON メタデータファイルを削除するスクリプト。

Google フォトを一括ダウンロード（Google Takeout）すると、
写真・動画ファイルに対応する JSON メタデータファイルが大量に生成される。
本スクリプトは、指定したディレクトリ配下を再帰的に探索し、
拡張子が `.json` のファイルをすべて削除する。

主な用途:
- Google Photos Takeout 後の不要ファイル整理
- 写真・動画ファイルのみを残したい場合のクリーンアップ

注意:
- 削除されたファイルは復元できないため、実行前にバックアップを推奨
"""

import os


def delete_json_files(base_dir="GooglePhotos"):
    """
    指定したディレクトリ配下に存在するJSONファイルを再帰的に削除する。

    Parameters
    ----------
    base_dir : str, optional
        JSON ファイルを削除する対象のルートディレクトリ。
        デフォルトは "GooglePhotos"。

    Behavior
    --------
    - base_dir 以下のすべてのサブディレクトリを再帰的に探索する
    - 拡張子が `.json` のファイルを削除する
    - 削除に成功したファイルパスを一覧表示する
    - 削除に失敗した場合はエラーメッセージを表示する

    Notes
    -----
    - ファイルは完全に削除され、ゴミ箱には移動されない
    - Google Photos Takeout で生成される
      写真・動画のメタデータ JSON 削除を想定している
    """

    # 削除したファイルパスを格納するリスト
    deleted_files = []

    # os.walk() は base_dir をルートとして再帰的にフォルダ・ファイルを探索する
    for root, dirs, files in os.walk(base_dir):
        # そのディレクトリ内にある全ファイルをループ処理
        for file in files:
            # ファイル名が .json で終わる（拡張子が .json の）ファイルだけ対象
            if file.endswith(".json"):
                # ディレクトリ(root) とファイル名を結合してフルパスを作成
                file_path = os.path.join(root, file)
                try:
                    # ファイル削除
                    os.remove(file_path)
                    # 削除したファイルをリストに保存
                    deleted_files.append(file_path)
                    # 削除ログを表示
                    print(f"Deleted: {file_path}")
                except Exception as e:
                    print(f"Failed to delete {file_path}: {e}")

    print("\n=== 削除完了 ===")
    # 削除したファイルが 1 件以上あれば一覧を表示
    if deleted_files:
        print("削除したファイル:")
        for f in deleted_files:
            # 削除したファイルパスを 1 行ずつ表示
            print(f" - {f}")
    else:
        # 削除対象が１つもなかった場合のメッセージ
        print("削除対象の .json ファイルはありませんでした。")


if __name__ == "__main__":
    delete_json_files("GooglePhotos")
