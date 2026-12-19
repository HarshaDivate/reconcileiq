"""Generate an exception-focused Excel workbook and BI-ready CSV."""
from pathlib import Path
import pandas as pd
from openpyxl.styles import Font, PatternFill
from openpyxl.chart import BarChart, Reference
from benchmark import scenario
from reconcile import reconcile

def main():
    bank,ledger,expected=scenario(10000)
    result=reconcile(bank,ledger)
    assert dict(zip(result.txn_id,result.status))==expected
    assert result.difference_cents.sum()==bank.cents.sum()-ledger.cents.sum()
    out=Path("output")
    out.mkdir(exist_ok=True)
    result.to_csv(out/"bi_results.csv",index=False)
    exceptions=result[result.status!="matched"]
    summary=result.groupby("status",as_index=False).agg(ids=("txn_id","count"),net_cents=("difference_cents","sum"))
    with pd.ExcelWriter(out/"advanced_report.xlsx",engine="openpyxl") as writer:
        for name,frame in [("Results",result),("Exceptions",exceptions),("Summary",summary)]:
            frame.to_excel(writer,sheet_name=name,index=False)
            ws=writer.sheets[name]
            ws.freeze_panes="A2"
            ws.auto_filter.ref=ws.dimensions
            for cell in ws[1]:
                cell.font=Font(bold=True,color="FFFFFF")
                cell.fill=PatternFill("solid",fgColor="17365D")
            for column in ws.columns:
                ws.column_dimensions[column[0].column_letter].width=24
        ws=writer.sheets["Summary"]
        end=len(result)+1
        ws["E1"]="Match rate"
        ws["E2"]=f'=COUNTIF(Results!G2:G{end},"matched")/COUNTA(Results!A2:A{end})'
        ws["E2"].number_format="0.00%"
        ws["E4"]="Net difference (cents)"
        ws["E5"]=f"=SUM(Results!F2:F{end})"
        chart=BarChart()
        chart.title="Transaction status"
        chart.add_data(Reference(ws,min_col=2,min_row=1,max_row=len(summary)+1),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=1,min_row=2,max_row=len(summary)+1))
        ws.add_chart(chart,"A10")
    print(summary.to_string(index=False))

if __name__=="__main__":
    main()
