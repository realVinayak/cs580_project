import argparse
import json
from pathlib import Path
from typing import List


def make_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument('--data_dir', required=True)
    parser.add_argument('--out_result', required=False)
    return parser

def parse_args(parser):
    parsed = parser.parse_args()
    if parsed.out_result is None:
        parsed.out_result = Path(parsed.data_dir) / "result.txt"
    else:
        parsed.out_result = Path(parsed.out_result)
    return parsed

class Row: ...

class Table:
    name: str
    rows: List[Row]
    columns: List[str]

    def __init__(self, name, rows, columns):
        self.name = name
        self.rows = rows
        self.columns = columns

    def __str__(self):
        return f"<Table: {self.name}. Columns: {self.columns}. Count: {len(self.rows)}>"


def just_read(file: str | Path):
    with open(file) as f:
        contents = f.read()
    return contents

def just_write(file: str | Path, content: str):
    with open(file, 'w') as f:
        f.write(content)
    return file

def json_parse(file):
    cont = just_read(file)
    return json.loads(cont)

def parse_table(spec: dict, path: Path) -> Table:
    file_name : Path = path / spec['file']
    attributes = list([att.lower() for att in spec['attributes']])
    row_count = spec['rows']
    with open(file_name) as f:
        lines = f.readlines()
    lines = [line.strip() for line in lines if len(line.strip()) > 0]
    assert len(lines) == row_count, "Got mismatch!"
    rows = []
    for line in lines:
        row_split = line.split(' ', len(attributes)-1)
        assert len(row_split) == len(attributes)
        row_inst = Row()
        for attr_idx, attr in enumerate(attributes):
            assert not hasattr(row_inst, attr), f"Trying to set {attr} on {row_inst} again!"
            setattr(row_inst, attr, row_split[attr_idx])
        rows.append(row_inst)

    table_name = file_name.name.split('.')[0]
    table = Table(table_name, rows, attributes)
    print("created table: ", str(table))
    return table

def parse_tables(raw_data_dir: str | Path):
    if isinstance(raw_data_dir, str):
        data_dir = Path(raw_data_dir)
    else:
        data_dir = raw_data_dir

    schema_file = data_dir / "schema.json"
    assert schema_file.exists(), "expected schema file to exist!"
    schema = json_parse(schema_file)
    tables : List[Table] = []
    for relation in schema['relations']:
        tables.append(parse_table(relation, data_dir))

    return tables

def get_join_attr(tables: List[Table]):
    assert len(tables) == 2
    common_attr = set(tables[0].columns).intersection(set(tables[1].columns))
    assert len(common_attr) == 1
    return list(common_attr)[0]



def duplicate_remove(rows: List[Row], columns: List[str]):
    hash_set = set()
    # Sort the columns so that order is deterministic.
    columns_sorted = list(sorted(columns))
    final_rows = []
    for row in rows:
        column_values = tuple(getattr(row, column_name) for column_name in columns_sorted)
        # Row exists, skip over it.
        if column_values in hash_set:
            continue

        hash_set.add(column_values)
        final_rows.append(row)

    return final_rows


def dump_table(table: Table, extra_meta: list[str] = None):
    if extra_meta is None:
        extra_meta = []
    meta_info = [
        f"Table Name: {table.name}",
        f"Columns: {table.columns}",
        f"Row Count: {len(table.rows)}",
        *extra_meta
    ]

    all_info = [*meta_info, '#################################']

    header = [table.columns]
    row_values = [[str(getattr(row, column)) for column in table.columns] for row in table.rows]
    rows = [*header, *row_values]
    row_str = '\n'.join(['\t'.join(row) for row in rows])
    all_info = [*all_info, row_str]

    combined = '\n'.join(all_info)
    return combined

def convert_to_table(result, columns, name="join_result"):
    final_join_rows = []
    for tup in result:
        row = Row()
        for col, value in zip(columns, tup):
            setattr(row, col, value)
        final_join_rows.append(row)
    return Table(name, final_join_rows, columns)