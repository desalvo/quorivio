"""Check the reachable tag tree after PDF finishing, without claiming PDF/UA."""
from collections import Counter
import re


def check_manual(pdf, lang, version):
    def require(ok, detail):
        if not ok:
            raise ValueError(f'{pdf.name}: {detail}')

    key = pdf.xref_get_key
    catalog = pdf.pdf_catalog()
    require(key(catalog, 'MarkInfo/Marked') == ('bool', 'true'), 'unmarked PDF')
    require(key(catalog, 'Lang')[1] == lang and pdf.metadata['title'], 'language or title')
    cover = pdf[0].get_text()
    require(version in cover and 'Build RC293' not in cover and
            ('Edizione del manuale' if lang == 'it' else 'Manual edition') in cover, 'edition')
    kind, ref = key(catalog, 'StructTreeRoot')
    require(kind == 'xref', 'missing structure tree')
    root = int(ref.split()[0])
    require(key(root, 'ParentTree')[0] == 'xref', 'missing parent tree')
    parents = set()
    for page in pdf:
        group, index = key(page.xref, 'StructParents')
        require(group == 'int' and index not in parents, 'missing or repeated page parent')
        parents.add(index)
        for link in page.get_links():
            require('file' not in link and not link.get('uri', '').lower().startswith('file:'), 'local link')
            if 'page' in link:
                require(0 <= link['page'] < len(pdf), 'broken link')

    counts = Counter()
    seen = set()
    def visit(node):
        require(node not in seen, 'repeated structure element')
        seen.add(node)
        tag = key(node, 'S')[1]
        if tag == '/Figure':
            kind, text = key(node, 'Alt')
            require(kind == 'string' and text.strip(), 'missing alternative text')
        if node != root:
            counts[tag] += 1
        for child in re.findall(r'(\d+) 0 R', key(node, 'K')[1]):
            xref = int(child)
            if key(xref, 'Type')[1] == '/StructElem':
                require(key(xref, 'P')[1] == f'{node} 0 R', 'wrong structure parent')
                visit(xref)
    visit(root)
    for tag in ('/Document', '/H1', '/H2', '/Table', '/TR', '/TH', '/TD', '/Figure', '/Link'):
        require(counts[tag] > 0, 'missing ' + tag)
    return dict(counts)
