from pathlib import Path
P=Path(__file__).parent
(P/'index.html').write_text((P/'dashboard.template.html').read_text().replace('__DATA__',(P/'metrics.json').read_text()))
