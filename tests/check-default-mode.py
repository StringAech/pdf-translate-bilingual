import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'pdf-translate' / 'scripts'))
import run
import pdf_job

args = ['prepare', '--source', 'input.pdf', '--job-dir', 'job', '--source-lang', 'en', '--target-lang', 'zh']
for parser in (run.build_parser(), pdf_job.build_parser()):
    assert parser.parse_args(args).output_mode == 'bilingual'
    assert parser.parse_args(args + ['--output-mode', 'translated']).output_mode == 'translated'
print('Default and explicit output modes verified')
