from problem_1 import process_join
from yk import perform_reduction
from utils import dump_table, just_write, make_parser, parse_args, parse_tables
from time import perf_counter

def yannakakis(tables):              
    perform_reduction(tables)
    result = tables[0]
    for t in tables[1:]:
        result = process_join([result, t])
    return result

def ghw_join(tables):
    # create a bag for the triangle: R1, R2, R3
    join_result = process_join([tables[0], tables[1]]) # R1, R2
    #print("R1 join R2:", len(join_result.rows))
    pairs = {(getattr(r, "a1"), getattr(r, "a3")) for r in tables[2].rows} # filter for R3
    join_result.rows = [r for r in join_result.rows if (getattr(r, "a1"), getattr(r, "a3")) in pairs]
    updated = [join_result] + tables[3:]
    return yannakakis(updated)

def main():
    parser = make_parser()
    parsed = parse_args(parser)
    problem_parse_tables = parse_tables(parsed.data_dir)
    print("Read the tables!: ", problem_parse_tables)
    out = parsed.out_result  

    # GHW Join   
    start = perf_counter()
    print("Performing GHW Join...")
    ghw_result = ghw_join(problem_parse_tables)
    join_time = round(perf_counter() - start,4)
    ghw_path = out.with_stem(out.stem + "_ghw") 
    print("Join Result: ", [tuple(getattr(r, c) for c in ghw_result.columns) for r in ghw_result.rows],
      f"Took: {join_time}s")
    print("Dumping the result to: ", ghw_path)
    join_table_str = dump_table(ghw_result)
    just_write(ghw_path, join_table_str)
    print("Finished!")

if __name__ == '__main__':
    main()
