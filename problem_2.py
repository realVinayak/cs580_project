from problem_1 import process_join
from utils import dump_table, just_write, make_parser, parse_args, parse_tables
from yk import perform_reduction
from time import perf_counter

def main():
    
    parser = make_parser()
    parsed = parse_args(parser)
    problem_parse_tables = parse_tables(parsed.data_dir)
    print("Read the tables!: ", problem_parse_tables)
    print("Performing the reduction!")

    perform_reduction(problem_parse_tables)

    # So the tree really is bottom-up
    last_result = problem_parse_tables[0]
    join_time = 0
    for table_id in range(1, len(problem_parse_tables)):
        current_table = problem_parse_tables[table_id]
        print("Joining: ", last_result, current_table)
        _timer_start = perf_counter()
        last_result = process_join([last_result, current_table])
        _timer_end = perf_counter()
        join_time += (_timer_end - _timer_start)
    print("Dumping the result to: ", parsed.out_result)
    print("Join Result: ", last_result, f"Took: {join_time}s")
    join_table_str = dump_table(last_result, [f'Join Result Time: {join_time}'])
    just_write(parsed.out_result, join_table_str)
    print("Finished!")

if __name__ == '__main__':
    main()