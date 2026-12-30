"""Wabbit Quest v0.18 Python Portal. Run: python -i python_portal.py
Place beside mad_hatter_council.py. Stop other writers to this data folder first.
"""
import atexit
from pathlib import Path
import mad_hatter_council as council


def portal_help():
    print('Python Portal | trusted local programming workshop')
    print('n.status()              workspace counts')
    print('n.list()                registered Wabbits')
    print('n.search()              shared witnesses')
    print('c.inbox("player:Bunny")  your invitations')
    print('lib.status()            native world and historical archive')
    print('n.audit()               verify workspace evidence')
    print('n.explore(anima, "SSSIIP")  execute in Anima workspace (writes)')
    print('desk.tick()             process research goals (writes)')
    print('exit()                 close portal and return to shell')


if __name__ == '__main__':
    if council.VERSION != '0.18.0':
        raise RuntimeError('This portal is for Council v0.18.0')
    lib = council.EvolvingLibrary(council.ROOT / 'data')
    try:
        c = council.Council(lib)
    except BaseException:
        lib.close()
        raise
    desk = c.d
    n = desk.n
    anima = 'role:animator'
    # Python runs exit handlers in reverse registration order.
    atexit.register(lib.close)
    atexit.register(c.close)
    print('Wabbit Quest — Python Portal | Council ' + council.VERSION)
    print('Local only; external LLM disabled. Stop other writers first.')
    portal_help()
