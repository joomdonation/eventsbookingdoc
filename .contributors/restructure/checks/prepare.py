from pathlib import Path
import shutil, os
base = Path(os.environ['EB_DOCS_CHECKS_DIR'])
site = Path(os.environ['EB_DOCS_GRAV_ROOT'])
preview = base / 'preview'
shutil.copytree(site/'system',preview/'system',dirs_exist_ok=True)
for name in ['user/config/plugins','user/config/themes','cache','logs','tmp','backup','assets','images']:
    (preview/name).mkdir(parents=True,exist_ok=True)
for name in ['learn2','antimatter']:
    if (site/'user/themes'/name).exists():
        shutil.copytree(site/'user/themes'/name,preview/'user/themes'/name,dirs_exist_ok=True)
for name in ['anchors','breadcrumbs','markdown-notices','page-toc','simplesearch','highlight']:
    shutil.copytree(site/'user/plugins'/name,preview/'user/plugins'/name,dirs_exist_ok=True)
for name in ['site.yaml','versions.yaml']:
    if (site/'user/config'/name).exists(): shutil.copyfile(site/'user/config'/name,preview/'user/config'/name)
(preview/'user/config/system.yaml').write_text('''home:
  alias: /getting-started
pages:
  theme: learn2
  ignore_hidden: true
  markdown:
    extra: true
  process:
    markdown: true
    twig: false
cache:
  enabled: false
twig:
  cache: false
assets:
  css_pipeline: false
  js_pipeline: false
session:
  enabled: false
errors:
  display: true
debugger:
  enabled: false
''',encoding='utf-8')
(preview/'user/config/plugins/simplesearch.yaml').write_text('enabled: true\nroute: /search\nfilters:\n  category: docs\n',encoding='utf-8')
print('Prepared isolated Grav runtime:',preview)
repo=Path(os.environ['EB_DOCS_REPO_ROOT'])
for folder in repo.iterdir():
    if folder.is_dir() and folder.name[:2].isdigit():
        shutil.copytree(folder,preview/'user/pages'/folder.name,dirs_exist_ok=True)
print('Copied public page tree for rendering and media checks.')
