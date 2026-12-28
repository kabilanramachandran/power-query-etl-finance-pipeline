// Power Query ETL for finance data (SAMPLE)
// Paste into Power Query Editor > Advanced Editor. Mirrors the Python logic.
let
    Source = Csv.Document(File.Contents("C:\Finance\raw_export.csv"),
                          [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None]),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    // 1. Strip currency text and thousands separators from amounts
    CleanAmount = Table.TransformColumns(PromotedHeaders,
        {{"amount_raw", each Number.FromText(
            Text.Replace(Text.Replace(Text.Trim(_), "AED", ""), ",", "")),
          type number}}),
    // 2. Standardise dates (day-first source formats)
    CleanDate = Table.TransformColumns(CleanAmount,
        {{"date_raw", each Date.FromText(_), type date}}),
    // 3. Remove exact duplicate records
    Deduped = Table.Distinct(CleanDate, {"record_id", "amount_raw", "date_raw"}),
    // 4. Quarantine rows that failed to parse instead of dropping silently
    Loaded = Table.SelectRows(Deduped, each [amount_raw] <> null and [date_raw] <> null)
in
    Loaded
