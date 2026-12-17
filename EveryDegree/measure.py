"""Run a command locally with Linux process metrics."""
import os,sys,resource,time,platform,subprocess
from pathlib import Path
if __name__=='__main__':
    print(platform.platform(),platform.python_version(),flush=True)
    print(next(l for l in Path('/proc/cpuinfo').read_text().splitlines() if 'model name' in l),flush=True)
    print('$',*sys.argv[1:],flush=True)
    t=time.perf_counter()
    rc=subprocess.run(sys.argv[1:]).returncode
    ru=resource.getrusage(resource.RUSAGE_CHILDREN)
    print(f'exit={rc} wall_s={time.perf_counter()-t:.3f} user_s={ru.ru_utime:.3f} sys_s={ru.ru_stime:.3f} peak_rss_KiB={ru.ru_maxrss}',flush=True)
    sys.exit(rc)
