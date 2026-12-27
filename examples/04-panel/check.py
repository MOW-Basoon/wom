"""Run the worked examples with no flags. Use --full for the edit grid."""
import argparse
import platform
import sqlite3

import chains
import compare
import complement
import notice
import patches
import preserve
import questions
import priority
import updates


def main():
    if not __debug__:
        raise RuntimeError('Run without -O or PYTHONOPTIMIZE.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='Include all correction and transfer tests')
    args = parser.parse_args()
    print('Python',platform.python_version(),'SQLite',sqlite3.sqlite_version)
    tables = compare.reference()
    chains.examples(tables)
    chains.scope()
    compare.compare(tables)
    questions.run(tables)
    complement.run(tables)
    patches.experiment(tables)
    if args.full:
        changes, _, _ = updates.run(tables)
        chains.two_steps(tables)
        notice.run(tables)
        priority.sensitivity(tables)
        cross = preserve.compare(tables)
        assert changes['trials']-changes['retired'] == cross['active']
        assert changes['with_history'] == cross['checks']
        assert changes['rebuilt'] == cross['match_rebuild']
        assert changes['rebuild'] == cross['eight_rebuild']
        print('04 full OK')
    else:
        print('04 core OK')


if __name__ == '__main__':
    main()
