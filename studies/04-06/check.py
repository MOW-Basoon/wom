"""Run all three synthetic studies from the repository root or this directory."""
import platform
import sqlite3
import subprocess

import corrections
import handoff
import nominations
import questions


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled. Remove -O and PYTHONOPTIMIZE.')
    print('Python', platform.python_version(), 'SQLite', sqlite3.sqlite_version,
          'Node.js', subprocess.check_output(['node', '--version'], text=True).strip())
    handoff.run()
    corrections.run()
    nominations.run()
    questions.run()
    print('04-06 OK')
