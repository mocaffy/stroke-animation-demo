#!/usr/bin/env python3
# Usage: python split_svg_paths.py input.svg output.svg
import sys, re
import xml.etree.ElementTree as ET

if len(sys.argv) < 3:
    print("Usage: python split_svg_paths.py input.svg output.svg", file=sys.stderr)
    sys.exit(1)

inp, outp = sys.argv[1], sys.argv[2]
tree = ET.parse(inp)
root = tree.getroot()

def local(tag):
    return tag.rsplit('}', 1)[-1] if '}' in tag else tag

split_re = re.compile(r'(?=[Mm])')

def split_d(d):
    if not d: return []
    return [p.strip() for p in split_re.split(d.strip()) if p.strip()]

for parent in list(root.iter()):
    children = list(parent)
    for i, el in enumerate(children):
        if local(el.tag) != 'path':
            continue
        d = el.get('d')
        if not d:
            continue
        segs = split_d(d)
        if len(segs) <= 1:
            continue
        attrs = {k: v for k, v in el.attrib.items() if k not in ('d', 'style')}
        insert_at = i
        for seg in segs:
            parent.insert(insert_at, ET.Element(el.tag, {**attrs, 'd': seg}))
            insert_at += 1
        parent.remove(el)

ET.register_namespace('', "http://www.w3.org/2000/svg")
tree.write(outp, encoding='utf-8', xml_declaration=True)
