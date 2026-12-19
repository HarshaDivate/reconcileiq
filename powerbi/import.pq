// Set CsvPath to the full local path of output/bi_results.csv.
let
    Source = Csv.Document(File.Contents(CsvPath), [Delimiter=",", Columns=7, Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"txn_id", type text}, {"bank_count", Int64.Type}, {"ledger_count", Int64.Type}, {"bank_cents", Int64.Type}, {"ledger_cents", Int64.Type}, {"difference_cents", Int64.Type}, {"status", type text}}, "en-US")
in
    Typed
