

from time import perf_counter
from typing import List

from utils import Row, Table, dump_table, duplicate_remove, get_join_attr, just_write, make_parser, parse_args, parse_tables


def set_values(row: Row, columns: List[str], ref_tuple: Row):
    for column in columns:
        assert not hasattr(row, column)
        setattr(row, column, getattr(ref_tuple, column))

# Assumes the two tables in the join.
def process_join(tables: List[Table]):
    assert len(tables) == 2
    join_attr = get_join_attr(tables)

    left_side = tables[0]
    right_side = tables[1]
    assert left_side.columns.index(join_attr) == len(left_side.columns)-1
    assert right_side.columns.index(join_attr) == 0
    # Build a hash table on the right side using the common attr
    hash_table = dict()

    for right_idx, right_tuple in enumerate(right_side.rows):
        attr_value = getattr(right_tuple, join_attr)
        if attr_value not in hash_table:
            hash_table[attr_value] = []
        hash_table[attr_value].append(right_idx)

    left_columns = list(left_side.columns)
    right_columns = list(right_side.columns[1:])
    new_table_columns = list([*left_columns, *right_columns])
    join_rows = []

    # Now, the value is probed.
    for left_tuple in left_side.rows:
        probe_value = getattr(left_tuple, join_attr)
        # No match case.
        if probe_value not in hash_table:
            continue

        right_indexes = hash_table[probe_value]
        
        for right_idx in right_indexes:
            join_result_row = Row()
            # Copy all the values from the left side first.
            set_values(join_result_row, left_side.columns, left_tuple)
            # Only copy the remaining values 
            set_values(join_result_row, right_columns, right_side.rows[right_idx])
            join_rows.append(join_result_row)

    # # Need to perform a dup check to see if the values already exist.
    # final_join_rows = duplicate_remove(join_rows, new_table_columns)
    final_join_rows = join_rows
    join_result_table = Table(
        f"join_{left_side.name}_{right_side.name}",
        final_join_rows,
        new_table_columns
    )
    return join_result_table


def main():
    parser = make_parser()
    parsed = parse_args(parser)
    problem_parse_tables = parse_tables(parsed.data_dir)
    print("Read the tables!: ", problem_parse_tables)
    print("Performing the join!")
    _timer_start = perf_counter()
    join_table = process_join(problem_parse_tables)
    _timer_end = perf_counter()
    join_time = (_timer_end - _timer_start)
    print("Dumping the result to: ", parsed.out_result)
    print("Join Result: ", join_table, f"Took: {join_time}s")
    join_table_str = dump_table(join_table, [f'Join Result Time: {join_time}'])
    just_write(parsed.out_result, join_table_str)
    print("Finished!")



if __name__ == '__main__':
    main()
