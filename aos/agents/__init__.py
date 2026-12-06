from . import naive, null, oracle
AGENTS = {m.name: m for m in (null, naive, oracle)}
