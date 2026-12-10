# checks if two result files are equal.

import argparse

from utils import just_read

def simple_parse(file):
    content = just_read(file)
    content_split = content.split('\n')
    saw_comment = False
    table = set()
    for line in content_split:
        line = line.strip()
        if len(line) == 0: continue
        if saw_comment:
            table.add(tuple(line.split('\t')))
            continue
        if '#' in line:
            saw_comment = True
    return table

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True)
    parser.add_argument('--target', required=True)
    parsed = parser.parse_args()

    src_table = simple_parse(parsed.src)
    target_table = simple_parse(parsed.target)
    if src_table != target_table:
        print("Got mismatch between sets!", src_table.symmetric_difference(target_table))
    else:
        print(f"Len src: {len(src_table)}")
        print(f"Len target: {len(target_table)}")
        print("set equal!")
if __name__ == '__main__':
    main()