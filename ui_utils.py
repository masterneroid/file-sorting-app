"""PySide6 arayüzü için ortak yardımcı fonksiyonlar."""

from typing import Dict, Sequence

from PySide6.QtCore import Qt
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QTextEdit


def fill_table(table: QTableWidget, rows: Sequence[Sequence[str]],
               headers: Sequence[str] = ()) -> None:
    """Tabloyu satır listesiyle doldur (hücreler ortalanır)."""
    if headers:
        table.setHorizontalHeaderLabels(list(headers))

    table.setRowCount(len(rows))
    for row_index, row in enumerate(rows):
        for column_index, cell in enumerate(row):
            item = QTableWidgetItem(cell)
            item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_index, column_index, item)


def fill_count_table(table: QTableWidget, counts: Dict[str, int],
                     headers: Sequence[str] = ()) -> None:
    """Ad/sayı sözlüğünü iki sütunlu tabloya yaz."""
    fill_table(table, [[key, str(value)] for key, value in counts.items()], headers)


def append_log_line(text_edit: QTextEdit, entry: str, max_lines: int = 0) -> None:
    """Metin alanının sonuna satır ekle, gerekirse eski satırları kırp."""
    current_text = text_edit.toPlainText()

    if max_lines > 0:
        lines = current_text.split('\n')
        if len(lines) > max_lines:
            current_text = '\n'.join(lines[-max_lines:])

    text_edit.setText(current_text + entry)

    cursor = text_edit.textCursor()
    cursor.movePosition(QTextCursor.MoveOperation.End)
    text_edit.setTextCursor(cursor)


def library_status_text(statuses: Sequence[tuple]) -> str:
    """(etiket, mevcut mu) çiftlerini durum metnine çevir."""
    return " | ".join(f"{'✓' if available else '✗'} {label}"
                      for label, available in statuses)
