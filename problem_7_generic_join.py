from utils import dump_table, just_write, make_parser, parse_args, parse_tables, convert_to_table
from time import perf_counter
from collections import Counter
stats = Counter()

attr = ['a1', 'a2', 'a3', 'a4', 'a5', 'a6', 'a7', 'a8', 'a9', 'a10']

# {a1: [R1, R2]..}
def build_hash(tables):
    hash = {}
    for t in tables:
        for c in t.columns:
            if c in hash:
                hash[c].append(t)
            else:
                hash[c] = [t]
    return hash

def intersect(lists):
    smallest = min(lists, key=len)        
    result = []
    for v in smallest:                    
        if all(v in other for other in lists):   
            result.append(v)
    return result

def build_index(R):
    index = {}                            
    for row in R.rows:
        v1 = getattr(row, R.columns[0])
        v2 = getattr(row, R.columns[1])
        index.setdefault(v1, set()).add(v2)
    return index

def genericjoin(attr, nodes, hash):
    if len(attr) == 1:
        values = intersect([nodes[R.name] for R in hash[attr[0]]])
        #stats[attr[0]] += len(values)
        return [(v,) for v in values] 

    W = attr[0]
    J = attr[1:]

    L = genericjoin([W], nodes, hash)
    out = []

    for (t,) in L:
        new_nodes = dict(nodes)
        for R in hash[W]:
            if isinstance(nodes[R.name], dict):
                new_nodes[R.name] = nodes[R.name][t]
        q_t = genericjoin(J, new_nodes, hash)
        for rest in q_t:
            out.append((t,) + rest)    
    return out

def main():
    parser = make_parser()
    parsed = parse_args(parser)
    problem_parse_tables = parse_tables(parsed.data_dir)
    print("Read the tables!: ", problem_parse_tables)
    out = parsed.out_result  

    # Generic Join
    for R in problem_parse_tables:
        assert attr.index(R.columns[0]) < attr.index(R.columns[1]), R.name

    start = perf_counter()
    nodes = {R.name: build_index(R) for R in problem_parse_tables}
    hash = build_hash(problem_parse_tables)

    print("Performing Generic Join...")
    join_table = convert_to_table(genericjoin(attr, nodes, hash), attr, name="generic_join")
    join_time = round(perf_counter() - start,4)
    #print(stats)
    gj_path = out.with_stem(out.stem + "_generic_join") 
    print("Join Result: ", [tuple(getattr(r, c) for c in join_table.columns) for r in join_table.rows], f"Took: {join_time}s")
    print("Dumping the result to: ", gj_path)
    join_table_str = dump_table(join_table)
    just_write(gj_path, join_table_str)
    print("Finished!")

if __name__ == '__main__':
    main()
