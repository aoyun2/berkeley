"""Retypeset the introduction to the original Fourier pilot with pdflatex."""
import os, re, subprocess, sys, tempfile
from pathlib import Path
import pymupdf as pdf

def make(original, output):
    doc = pdf.open(original)
    assert len(doc)==15 and 'the converse' in doc[1].get_text()
    templates=Path(__file__).resolve().parents[1]/'templates'
    tex=(templates/'fourier-opening.tex').read_text(encoding='utf8')
    urls=[a['uri'] for p in list(doc)[:2] for a in p.get_links()]
    for i,u in enumerate(urls):
        tex=tex.replace('URL'+str(i),u)
    with tempfile.TemporaryDirectory() as work:
        work=Path(work)
        for i,box in enumerate([(199,548,448,609),(130,296,480,437),(136,51,476,277),(202,51,409,192)]):
            doc[i].get_pixmap(clip=box,dpi=480).save(work/f'wave{i}.png')
        (work/'front.tex').write_text(tex,encoding='utf8')
        env=os.environ.copy()
        env['TEXINPUTS']='.'+os.pathsep+str(templates)+os.pathsep+env.get('TEXINPUTS','')+os.pathsep
        for _ in range(2):
            subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','front.tex'],cwd=work,env=env,check=True)
        assert 'Overfull' not in (work/'front.log').read_text(errors='ignore')
        src=pdf.open(stream=(work/'front.pdf').read_bytes(),filetype='pdf')
    assert len(src)==4
    old=doc.resolve_names()
    new=src.resolve_names()
    for i in range(4):
        p=doc[i]
        for a in p.get_links():p.delete_link(a)
        blank=doc.get_new_xref()
        doc.update_object(blank,'<<>>')
        doc.update_stream(blank,b' ')
        p.set_contents(blank)
        doc.xref_set_key(p.xref,'Resources','<<>>')
        p=doc.reload_page(p)
        p.show_pdf_page(p.rect,src,i)
        for a in src[i].get_links():
            if a['kind']==pdf.LINK_URI:p.insert_link(dict(kind=pdf.LINK_URI,uri=a['uri'],**{'from':a['from']}))
    for x in range(1,doc.xref_length()):
        data=doc.xref_object(x)
        if '/Names [' not in data:continue
        for name,num in re.findall(r'\(([^)]+)\)\s+(\d+) 0 R',data):
            if name not in old or old[name]['page']>=4:continue
            dest=new.get(name)
            if not dest or name.startswith('page.'):continue
            px,py=dest['to']
            doc.update_object(int(num),f"<< /D [{doc.page_xref(dest['page'])} 0 R /XYZ {px} {py} null] >>")
    toc=doc.get_toc()
    toc[0][1]='Periodic functions'
    toc[2][1]='Orthogonal coordinates'
    toc.insert(3,[2,'Fourier coefficients',3])
    doc.set_toc(toc)
    doc.save(output,garbage=4,deflate=True)
    test=pdf.open(output)
    assert set(old)<=set(test.resolve_names())
    assert all(test[i].get_text()==doc[i].get_text() for i in range(4,15))
    assert test.resolve_names()['equation.7']['page']==2
    print(len(test),len(old),len(test.resolve_names()),sum(len(p.get_links()) for p in test))
if __name__=='__main__':
    make(*sys.argv[1:])