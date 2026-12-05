"""Render an isolated copy of the guide using an existing Grav installation.

No HTTP server, network downloads, production-site writes, or Git mutations.
"""
from pathlib import Path
import argparse, os, subprocess, sys, tempfile

here=Path(__file__).resolve().parent
root=here.parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--grav-root',type=Path,default=Path('D:/www/docs/eventsbooking'))
parser.add_argument('--work-dir',type=Path)
args=parser.parse_args()
site=args.grav_root.resolve()
if not (site/'vendor/autoload.php').is_file():parser.error('Grav vendor/autoload.php not found')
work=args.work_dir.resolve() if args.work_dir else Path(tempfile.mkdtemp(prefix='eb-docs-checks-'))
if work.is_relative_to(root) or work.is_relative_to(site):parser.error('Use a temporary directory outside the repository and installed site')
work.mkdir(parents=True,exist_ok=True)
env=dict(os.environ,EB_DOCS_CHECKS_DIR=str(work),EB_DOCS_GRAV_ROOT=str(site),EB_DOCS_REPO_ROOT=str(root))
for command in [[sys.executable,str(here/'checks/prepare.py')],['php',str(here/'checks/audit.php')],[sys.executable,str(here/'verify.py')]]:
    subprocess.run(command,env=env,cwd=root,check=True)
print('Isolated HTML samples and detailed runtime audit:',work)
