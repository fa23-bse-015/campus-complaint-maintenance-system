import re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak,
                                Image, KeepTogether, NextPageTemplate, ListFlowable, ListItem, Preformatted, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.utils import ImageReader

from pathlib import Path
_win_fonts=Path("C:/Windows/Fonts")
_font_sets=[(_win_fonts/"times.ttf",_win_fonts/"timesbd.ttf",_win_fonts/"timesi.ttf",_win_fonts/"timesbi.ttf",_win_fonts/"consola.ttf"),
            (Path("/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"),Path("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"),Path("/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"),Path("/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"),Path("/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf"))]
_fonts=next((fs for fs in _font_sets if all(f.exists() for f in fs)),None)
if not _fonts: raise FileNotFoundError("Times New Roman or Liberation fonts are required to build the PDF report")
for n,f in zip(("TNR","TNR-B","TNR-I","TNR-BI"),_fonts[:4]): pdfmetrics.registerFont(TTFont(n,str(f)))
pdfmetrics.registerFontFamily("TNR",normal="TNR",bold="TNR-B",italic="TNR-I",boldItalic="TNR-BI")
pdfmetrics.registerFont(TTFont("MONO",str(_fonts[4])))

PUR=colors.HexColor("#4B1F7A"); PUR2=colors.HexColor("#6B3FA0"); LAV=colors.HexColor("#F1EAF9"); LAV2=colors.HexColor("#E2D6F0"); GREY=colors.HexColor("#5E5470")
W,H=A4; LM=RM=2.5*cm; TM=2.6*cm; BM=2.4*cm; FW=W-LM-RM

body=ParagraphStyle("body",fontName="TNR",fontSize=11,leading=16.5,alignment=TA_JUSTIFY,spaceAfter=5)
h1s=ParagraphStyle("h1",keepWithNext=1,fontName="TNR-B",fontSize=18,leading=24,textColor=PUR,spaceBefore=0,spaceAfter=10)
h2s=ParagraphStyle("h2",keepWithNext=1,fontName="TNR-B",fontSize=13.5,leading=19,textColor=PUR,spaceBefore=12,spaceAfter=5)
h3s=ParagraphStyle("h3",keepWithNext=1,fontName="TNR-B",fontSize=11.5,leading=16.5,textColor=PUR2,spaceBefore=8,spaceAfter=3)
cell=ParagraphStyle("cell",fontName="TNR",fontSize=9.2,leading=11.6,alignment=TA_LEFT)
cellc=ParagraphStyle("cellc",parent=cell,alignment=TA_CENTER)
cellh=ParagraphStyle("cellh",parent=cell,fontName="TNR-B",textColor=colors.white,alignment=TA_CENTER)
cap=ParagraphStyle("cap",fontName="TNR-BI",fontSize=9.5,leading=12.5,textColor=GREY,alignment=TA_CENTER,spaceBefore=3,spaceAfter=9)
tcapS=ParagraphStyle("tcap",parent=cap,keepWithNext=1,alignment=TA_LEFT,spaceBefore=6,spaceAfter=3)
tocs=[ParagraphStyle("t0",fontName="TNR-B",fontSize=11.5,leading=19,leftIndent=0,textColor=PUR),
      ParagraphStyle("t1",fontName="TNR",fontSize=10.5,leading=15.5,leftIndent=18)]

def fix(t): return re.sub(r"&(?!amp;|lt;|gt;|#)", "&amp;", t)
def p(t,st=body): return Paragraph(fix(t),st)
def h1(t): return Paragraph(fix(t),h1s)
def h2(t): return Paragraph(fix(t),h2s)
def h3(t): return Paragraph(fix(t),h3s)
def sp(n=6): return Spacer(1,n)
def bullets(items,st=body):
    return ListFlowable([ListItem(Paragraph(fix(i),ParagraphStyle("li",parent=st,spaceAfter=2)),leftIndent=16,bulletColor=PUR) for i in items],
                        bulletType="bullet",start="•",leftIndent=16,bulletFontSize=10)
def numbered(items,st=body):
    return ListFlowable([ListItem(Paragraph(fix(i),ParagraphStyle("li",parent=st,spaceAfter=2)),leftIndent=18) for i in items],bulletType="1",leftIndent=18,bulletFontName="TNR-B")

_t=[0]; _f=[0]
def table(title,head,rows,widths=None,center=(),bold0=False,fs=None,zebra=True,hl=None):
    _t[0]+=1
    st,stc,sth=cell,cellc,cellh
    if fs: st=ParagraphStyle("c2",parent=cell,fontSize=fs,leading=fs*1.27); stc=ParagraphStyle("c2c",parent=st,alignment=TA_CENTER)
    data=[[Paragraph(fix(str(h)),sth) for h in head]]
    for r in rows:
        data.append([Paragraph(fix(("<b>%s</b>"%c) if (bold0 and i==0) else str(c)),stc if i in center else st) for i,c in enumerate(r)])
    ws=[FW*w for w in widths] if widths else [FW/len(head)]*len(head)
    t=Table(data,colWidths=ws,repeatRows=1)
    sty=[("BACKGROUND",(0,0),(-1,0),PUR),("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#B9A6D3")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
         ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),3.5),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5)]
    if zebra:
        for i in range(2,len(data),2): sty.append(("BACKGROUND",(0,i),(-1,i),LAV))
    for (r,bg) in (hl or []): sty.append(("BACKGROUND",(0,r),(-1,r),bg))
    t.setStyle(TableStyle(sty))
    out=[]
    if title: out.append(Paragraph("<b>Table %d:</b> %s"%(_t[0],fix(title)),tcapS))
    out+= [t,Spacer(1,9)]
    return out if len(rows)>12 else [KeepTogether(out)]
def kv(title,pairs,w0=0.28):
    _t[0]+=1
    data=[[Paragraph("<b>%s</b>"%fix(k),cell),Paragraph(fix(v),cell)] for k,v in pairs]
    t=Table(data,colWidths=[FW*w0,FW*(1-w0)])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.5,colors.HexColor("#B9A6D3")),("BACKGROUND",(0,0),(0,-1),LAV2),("VALIGN",(0,0),(-1,-1),"TOP"),
        ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),3.5),("LEFTPADDING",(0,0),(-1,-1),5)]))
    return [Paragraph("<b>Table %d:</b> %s"%(_t[0],fix(title)),tcapS),t,Spacer(1,9)]
def fig(path,caption,width=FW*0.97):
    _f[0]+=1; r=ImageReader(path); iw,ih=r.getSize(); w=min(width,FW); 
    return KeepTogether([Image(path,width=w,height=w*ih/iw),Paragraph("<b>Figure %d:</b> %s"%(_f[0],fix(caption)),cap)])
def code(txt): 
    return Preformatted(txt,ParagraphStyle("code",fontName="MONO",fontSize=8,leading=10.2,backColor=colors.HexColor("#F5F2FA"),borderColor=colors.HexColor("#B9A6D3"),borderWidth=.6,borderPadding=6,spaceAfter=10))

class Doc(BaseDocTemplate):
    def __init__(self,fn,**kw):
        super().__init__(fn,pagesize=A4,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM,**kw)
        fr=Frame(LM,BM,FW,H-TM-BM,id="f",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="cover",frames=[Frame(LM,BM,FW,H-TM-BM,id="c")],onPage=cover_bg),
                               PageTemplate(id="main",frames=[fr],onPage=hf)])
        self._n=0
    def afterFlowable(self,fl):
        if isinstance(fl,Paragraph) and fl.style.name in("h1","h2"):
            lvl=0 if fl.style.name=="h1" else 1; txt=fl.getPlainText(); key="k%d"%(abs(hash(txt))%10**9)
            self.canv.bookmarkPage(key); self.canv.addOutlineEntry(txt,key,level=lvl,closed=lvl==0)
            self.notify("TOCEntry",(lvl,txt,self.page-1,key))

def cover_bg(c,d):
    c.saveState(); c.setFillColor(PUR); c.rect(0,H-7.2*cm,W,7.2*cm,fill=1,stroke=0)
    c.setFillColor(colors.HexColor("#C9A45C")); c.rect(0,H-7.45*cm,W,.25*cm,fill=1,stroke=0)
    c.setFillColor(PUR); c.rect(0,0,W,1.4*cm,fill=1,stroke=0)
    c.setFillColor(colors.white); c.circle(W/2,H-3.4*cm,2.0*cm,fill=1,stroke=0)
    c.drawImage("fig/logo.png",W/2-1.75*cm,H-3.4*cm-1.8*cm,width=3.5*cm,height=3.5*cm*229/219,mask="auto")
    c.setFont("TNR-B",19); c.drawCentredString(W/2,H-6.15*cm,"COMSATS University Islamabad, Sahiwal Campus")
    pw=8.2*cm; ph=4.8*cm; gap=.6*cm; x0=(W-2*pw-gap)/2
    for i,n in enumerate(("fig/cover1.jpg","fig/cover2.jpg")):
        c.drawImage(n,x0+i*(pw+gap),1.9*cm,width=pw,height=ph); c.setStrokeColor(colors.HexColor("#C9A45C")); c.setLineWidth(1.5); c.rect(x0+i*(pw+gap),1.9*cm,pw,ph,fill=0)
    c.setFont("TNR",10); c.setFillColor(colors.white); c.drawCentredString(W/2,.55*cm,"Department of Computer Sciences  |  Final-term Examinations Fall-2026  |  CSE-494 Software Project Management")
    c.restoreState()
def hf(c,d):
    c.saveState(); c.setStrokeColor(PUR); c.setLineWidth(1.1); c.line(LM,H-2.0*cm,W-RM,H-2.0*cm); c.line(LM,1.75*cm,W-RM,1.75*cm)
    c.setFont("TNR-I",9); c.setFillColor(GREY)
    c.drawString(LM,H-1.75*cm,"CSE-494 Software Project Management  |  Final-term Fall-2026"); c.drawRightString(W-RM,H-1.75*cm,"Campus Complaint & Maintenance Management System")
    c.drawString(LM,1.28*cm,"COMSATS University Islamabad, Sahiwal Campus"); c.setFont("TNR-B",9.5); c.setFillColor(PUR); c.drawRightString(W-RM,1.28*cm,"Page %d"%(d.page-1))
    c.restoreState()
