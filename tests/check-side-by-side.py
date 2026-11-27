import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'pdf-translate' / 'scripts'))
import pymupdf
from pdf_replay import compose_bilingual
from pdf_validation import inspect_pdf, structural_errors, render_preview_pairs

with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    for name, text in [('source', 'English'), ('translation', 'Translation')]:
        with pymupdf.open() as doc:
            for i in range(3):
                page = doc.new_page(width=200.97, height=300)
                page.insert_text((20, 40), text + str(i))
            doc.save(d / (name + '.pdf'))
    compose_bilingual(d / 'source.pdf', d / 'translation.pdf', d / 'dual.pdf')
    with pymupdf.open(d / 'dual.pdf') as doc:
        assert len(doc) == 3 and abs(doc[0].rect.width - 401.94) < 0.01
        words = doc[0].get_text('words')
        assert any(w[4] == 'English0' and w[0] < 200.97 for w in words)
        assert any(w[4] == 'Translation0' and w[0] >= 200.97 for w in words)
    assert not structural_errors(inspect_pdf(d / 'source.pdf'), inspect_pdf(d / 'dual.pdf'), (1, 2, 3), bilingual=True)
    assert all(p.dimensions_match and p.output_nonblank for p in render_preview_pairs(d / 'source.pdf', d / 'dual.pdf', (1, 2, 3), d / 'preview', bilingual=True))
print('Side-by-side checks passed')
