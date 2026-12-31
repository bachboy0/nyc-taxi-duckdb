# アーキテクチャ

メダリオンアーキテクチャ（Bronze / Silver / Gold の3層）。

```mermaid
flowchart LR
    TLC[NYC TLC公式データ] --> Fetch[src/fetch_data.py]
    Fetch --> Bronze[(data/bronze<br/>生データ・変更禁止)]
    Bronze --> Silver[(data/silver<br/>型変換・異常フラグ)]
    Silver --> Gold[(data/gold<br/>集計表)]
    Gold --> Memo[memo/<br/>予測・結果・判定]
```

## 層の約束事

- Bronze：原本保管庫。上書き・加工しない。再現性の根拠
- Silver：1乗車＝1行。型を揃え、異常値には削除ではなくフラグを付ける
- Gold：用途別の集計だけ。生データに直接クエリを投げてレポートを作らない
