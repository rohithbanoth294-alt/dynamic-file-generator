
from pathlib import Path
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from schemas import FileGenerationRequest


OUTPUT_DIR = Path(__file__).parent / "generated_files"
OUTPUT_DIR.mkdir(exist_ok=True)


def generate_file(request: FileGenerationRequest) -> Path:
    filename = request.filename
    df = pd.DataFrame(request.data)
    if request.format == "csv":
        path = OUTPUT_DIR / f"{filename}.csv"
        df.to_csv(
            path,
            index=False,
            encoding="utf-8-sig"
        )
        return path
    if request.format == "excel":
        path = OUTPUT_DIR / f"{filename}.xlsx"
        df.to_excel(
            path,
            index=False
        )
        return path
    if request.format == "pdf":
        path = OUTPUT_DIR / f"{filename}.pdf"
        document = SimpleDocTemplate(
            str(path),
            pagesize=landscape(A4),
            title=filename,
        )
        table_data = [list(df.columns)]
        for row in request.data:
            row_data=[]
            for column in df.columns:
                value=row.get(column,"")
                row_data.append(str(value))
            table_data.append(row_data)
        table = Table(table_data, repeatRows=1)
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAF7")),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                    ("PADDING", (0, 0), (-1, -1), 6),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ]
            )
        )

        document.build([table])

        return path
