import csv
import json
import os
from xml.etree import ElementTree as ET
import yaml


class Exporter:
    def __init__(self, rows: list[dict], columns: list[str]):
        self.rows = rows
        self.columns = columns

    # ---------- JSON ----------
    def to_json(self, path: str):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.rows, f, ensure_ascii=False, indent=2)

    # ---------- XML ----------
    def _to_xml_element(self, parent, data):
        for key, value in data.items():
            if isinstance(value, dict):
                child = ET.SubElement(parent, key)
                self._to_xml_element(child, value)
            else:
                el = ET.SubElement(parent, key)
                el.text = "" if value is None else str(value)

    def to_xml(self, path: str):
        root = ET.Element("apartments")
        for row in self.rows:
            item = ET.SubElement(root, "apartment")
            self._to_xml_element(item, row)

        tree = ET.ElementTree(root)
        # Поддержка отступов (для Python 3.9+)
        if hasattr(ET, "indent"):
            ET.indent(tree, space="  ")
        tree.write(path, encoding="utf-8", xml_declaration=True)

    # ---------- YAML ----------
    def to_yaml(self, path: str):
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.rows, f, allow_unicode=True, sort_keys=False)

    # ---------- CSV ----------
    def _flatten(self, row: dict, prefix: str = "") -> dict:
        """Разворачивает вложенный словарь в плоскую структуру для CSV"""
        flat = {}
        for key, value in row.items():
            name = f"{prefix}_{key}" if prefix else key
            if isinstance(value, dict):
                flat.update(self._flatten(value, name))
            else:
                flat[name] = value
        return flat

    def to_csv(self, path: str):
        flat_rows = [self._flatten(r) for r in self.rows]

        # Собираем все возможные заголовки
        headers = list(self.columns)
        for r in flat_rows:
            for k in r:
                if k not in headers:
                    headers.append(k)

        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=headers, extrasaction="ignore")
            writer.writeheader()
            writer.writerows(flat_rows)

    # ---------- Всё сразу ----------
    def export_all(self, out_dir: str = "out"):
        os.makedirs(out_dir, exist_ok=True)
        self.to_json(os.path.join(out_dir, "data.json"))
        self.to_csv(os.path.join(out_dir, "data.csv"))
        self.to_xml(os.path.join(out_dir, "data.xml"))
        self.to_yaml(os.path.join(out_dir, "data.yaml"))
        print(f"Экспорт успешно завершен! Файлы лежат в: {os.path.abspath(out_dir)}")