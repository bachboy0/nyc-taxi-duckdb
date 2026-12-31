# NYC Taxi × Python + DuckDB

NYCイエロータクシーの乗車記録1か月分を、PythonとDuckDBで集計・検証する課題プロジェクト。

## 条件（固定）

- データ：NYC TLC公式のイエロータクシー乗車記録 2026年10月分＋ゾーン対応表
- 道具：Python + DuckDB。ライブラリ追加なし
- 構成：Bronze（生データ、変更禁止）→ Silver（型変換・異常フラグ、削除禁止）→ Gold（集計）
- 問い：4問固定（`docs/assignment.md`）
- 禁止：地図、ダッシュボード、機械学習

## 使い方

```bash
pip install duckdb
python src/fetch_data.py
```

データはNYC TLCの公式オープンデータで、無料・アカウント不要。
取得したファイルは `data/bronze/` に置かれ、リポジトリには含めない。

## 進め方

1問ごとに、予測1行 → SQL → 結果 → 判定 を `memo/` に残す。
1回1問で終わる単位とし、毎日ノルマにはしない。
