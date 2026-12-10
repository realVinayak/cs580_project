from problem_1 import process_join
from problem_7_generic_join import genericjoin, build_hash, build_index
from yk import perform_reduction
from utils import dump_table, just_write, make_parser, parse_args, parse_tables, convert_to_table
from time import perf_counter

attr = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8', 'a9', 'a10']

def yannakakis(tables):              
    perform_reduction(tables)
    result = tables[0]
    for t in tables[1:]:
        result = process_join([result, t])
    return result

def fhw_join(attr, tables):
    triangle = tables[:3]                                   
    hash = build_hash(triangle)
    nodes = {R.name: build_index(R) for R in triangle}

    triangle_result = genericjoin(attr[:3], nodes, hash)                      
    join_result = convert_to_table(triangle_result, attr[:3], "bag_triangle")
    updated = [join_result] + tables[3:]
    return yannakakis(updated)

def main():
    parser = make_parser()
    parsed = parse_args(parser)
    problem_parse_tables = parse_tables(parsed.data_dir)
    print("Read the tables!: ", problem_parse_tables)
    out = parsed.out_result  

    for R in problem_parse_tables:
        assert attr.index(R.columns[0]) < attr.index(R.columns[1]), R.name

    # FHW Join
    start = perf_counter()
    print("Performing FHW Join...")
    fhw_result = fhw_join(attr, problem_parse_tables)
    join_time = round(perf_counter() - start,4)
    fhw_path = out.with_stem(out.stem + "_fhw")
    print("Join Result: ", [tuple(getattr(r, c) for c in fhw_result.columns) for r in fhw_result.rows],
      f"Took: {join_time}s")
    
    print("Dumping the result to: ", fhw_path)
    join_table_str = dump_table(fhw_result)
    just_write(fhw_path, join_table_str)
    print("Finished!")

if __name__ == '__main__':
    main()
