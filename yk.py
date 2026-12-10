# this implements the reduction on all tables using YK. algorithm.

from typing import Any, List, NamedTuple, Tuple

from utils import Table, get_join_attr

# this performs an inplace modification on the left side of the table (removes any dangling tuples on just left side)
def perform_semi(left_side: Table, right_side: Table):
    join_attr = get_join_attr([left_side, right_side])
    right_side_values = set()

    for right_tuple in right_side.rows:
        attr_value = getattr(right_tuple, join_attr)
        right_side_values.add(attr_value)

    #print("Before SEMI Sweep: ", left_side)
    left_side.rows = [left_row for left_row in left_side.rows if getattr(left_row, join_attr) in right_side_values]
    #print("After SEMI Sweep: ", left_side)


def perform_reduction(tables: List[Table]):


    #print("Performing bottom-up sweep")
    for table_idx in range(len(tables)-1):
        left_side = tables[table_idx+1]
        right_side = tables[table_idx]
        perform_semi(left_side, right_side)


    #print("Performing top-down sweep")
    # Do the bottom-up sweep first.
    bottom_up_tables = tables[::-1]
    for table_idx in range(len(bottom_up_tables)-1):
        left_side = bottom_up_tables[table_idx+1]
        right_side = bottom_up_tables[table_idx]
        perform_semi(left_side, right_side)

