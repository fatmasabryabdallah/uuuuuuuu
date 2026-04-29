import pathlib
import re

for i in range(1, 5):
    p = pathlib.Path(f'd:/vertual 11/staff{i}.html')
    if p.exists():
        text = p.read_text('utf-8')
        text = re.sub(r'//\s*(\{ name:)', r'\1', text)
        p.write_text(text, 'utf-8')
        print(f'Uncommented teachers in {p.name}')

for i in range(1, 5):
    p = pathlib.Path(f'd:/vertual 11/students-year{i}.html')
    if p.exists():
        text = p.read_text('utf-8')
        text = text.replace('<!--<div class="search-section">', '<div class="search-section">')
        text = text.replace('</div>-->', '</div>')
        
        text = text.replace('/*function searchStudent() {', 'function searchStudent() {')
        text = text.replace('}*/', '}')
        
        p.write_text(text, 'utf-8')
        print(f'Uncommented search in {p.name}')
