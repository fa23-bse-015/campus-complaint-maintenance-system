import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from pm_data import *
plt.rcParams["font.family"]="Times New Roman"; plt.rcParams["font.size"]=10
P1,P2,P3,P4,GR="#4B1F7A","#6B3FA0","#9B7BC8","#E9DEF5","#6E6482"
def save(fig,name): fig.savefig(f"fig/{name}.png",dpi=200,bbox_inches="tight",facecolor="white"); plt.close(fig)
def box(ax,x,y,w,h,txt,fc=P4,ec=P1,tc="#1a1226",fs=8.5,bold=False,r=0.02):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",fc=fc,ec=ec,lw=1.2))
    ax.text(x+w/2,y+h/2,txt,ha="center",va="center",fontsize=fs,color=tc,fontweight="bold" if bold else "normal",wrap=True)
def arrow(ax,x1,y1,x2,y2,c=P1): ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=9,color=c,lw=1.1))
def canvas(w,h): 
    f,a=plt.subplots(figsize=(w,h)); a.set_xlim(0,100); a.set_ylim(0,100); a.axis("off"); return f,a

# 1 Organizational structure
f,a=canvas(7.5,4.2)
box(a,32,80,36,14,"Course Instructor / Project Sponsor\nMr. Bilal Shabbir Qaisar",P1,P1,"white",9,True)
box(a,32,52,36,14,"Project Manager\nAmna Khan (FA23-BSE-015)",P2,P1,"white",9,True)
for i,(t) in enumerate(["Business Analyst /\nScrum Master","System Designer /\nDeveloper","QA Tester","Documentation\nLead"]):
    x=2+i*24.5; box(a,x,18,22,14,t,P4); arrow(a,50,52,x+11,32)
arrow(a,50,80,50,66)
box(a,76,52,22,14,"Department of\nComputer Sciences (HoD)",P4,GR,fs=8); a.plot([68,76],[59,59],color=GR,ls="--",lw=1)
box(a,2,52,22,14,"University Admin &\nMaintenance Office\n(end users)",P4,GR,fs=8); a.plot([24,32],[59,59],color=GR,ls="--",lw=1)
a.text(50,6,"Project team (solid lines: reporting)   |   Stakeholders (dashed lines: consultation)",ha="center",fontsize=8,color=GR)
save(f,"org")

# 2 WBS
f,a=canvas(8.2,5.6)
box(a,22,90,56,8,"1.0 Campus Complaint & Maintenance Management System",P1,P1,"white",8.5,True)
cols=[("1.1 Project\nManagement",["1.1.1 Charter","1.1.2 Planning","1.1.3 Monitoring\n& control","1.1.4 PM report","1.1.5 Closure"]),
("1.2 Requirements\n& Design",["1.2.1 Requirements","1.2.2 Scope\nstatement","1.2.3 Data model (4 collections)","1.2.4 UI flow"]),
("1.3 Development",["1.3.1 Module 1:\nAuth & access","1.3.2 Module 2:\nComplaints","1.3.3 Module 3:\nAdmin & summary","1.3.4 React UI","1.3.5 Integration"]),
("1.4 Testing &\nQuality",["1.4.1 Test cases","1.4.2 Execution","1.4.3 Defect fixing","1.4.4 Test report"]),
("1.5 Deliverables",["1.5.1 Source code","1.5.2 Database\nexport","1.5.3 Screenshots","1.5.4 Demo"])]
w=18.4
for i,(h,items) in enumerate(cols):
    x=1+i*19.7; box(a,x,72,w,10,h,P2,P1,"white",8.5,True); arrow(a,50,90,x+w/2,82)
    for j,it in enumerate(items): box(a,x+1.5,60-j*11.5,w-3,9,it,P4,P3,fs=7.5)
save(f,"wbs")

# 3 Network diagram
f,a=canvas(9,3.9); W,Hh=6.8,11
L={"A1":(0,45),"A2":(1,45),"A4":(2,45),"A3":(2,88),"A5":(3,45),"A6":(4,60),"A9":(4,22),"A7":(5,76),"A8":(5,50),"A10":(6,76),"A11":(6,50),"A12":(7,60),"A13":(8,60),"A14":(9,60),"A15":(10,60),"A16":(11,60)}
crit=("A1","A2","A4","A5","A6","A8","A11","A12","A13","A14","A15","A16")
names={x[0]:x for x in ACT}; pos={k:(0.8+l*8.3,y) for k,(l,y) in L.items()}
for k,(x,y) in pos.items():
    c=k in crit; box(a,x,y,W,Hh,f"{k}\n{names[k][2]:g} h",P1 if c else P4,P1,"white" if c else "#1a1226",8,True,0.01)
for x in ACT:
    for p in [q.strip() for q in x[3].split(",") if q.strip()!="-"]:
        (x1,y1),(x2,y2)=pos[p],pos[x[0]]
        if p=="A3" and x[0]=="A15":
            a.plot([x1+W/2,x1+W/2,x2+W/2],[y1+Hh,98,98],color=P1,lw=1.1); a.plot([x2+W/2,x2+W/2],[98,y2+Hh+.3],color=P1,lw=1.1); arrow(a,x2+W/2,y2+Hh+6,x2+W/2,y2+Hh)
        else: arrow(a,x1+W,y1+Hh/2,x2,y2+Hh/2)
a.text(0.8,8,"Dark boxes = logical critical path (18.5 h with parallel resources). Light boxes (A3, A7, A9, A10) carry float. Single-resource duration = 24 h.",fontsize=7.8,color=GR)
save(f,"network")

# 4 Gantt
S=schedule(); f,a=plt.subplots(figsize=(8.4,4.8))
for i,(k,n,h,s,e,_,r) in enumerate(S):
    a.barh(len(S)-i,h,left=s,color=P2 if s<8 else (P3 if s<16 else "#B9A3D6"),edgecolor=P1,height=.62)
    a.text(s+h/2,len(S)-i,f"{h:g}h",ha="center",va="center",color="white" if s<8 else "#1a1226",fontsize=7.5)
a.set_yticks(range(len(S),0,-1)); a.set_yticklabels([f"{x[0]}  {x[1][:40]}" for x in S],fontsize=7.8)
for d in (8,16): a.axvline(d,color=P1,ls="--",lw=1)
for i,t in enumerate(["DAY 1","DAY 2","DAY 3"]): a.text(i*8+4,len(S)+1.1,t,ha="center",fontweight="bold",color=P1)
a.set_xlim(0,24); a.set_xticks(range(0,25,2)); a.set_xlabel("Elapsed working hours (8 working hours per day, 24 hours total)"); a.grid(axis="x",alpha=.25)
a.spines[["top","right"]].set_visible(False); save(f,"gantt")

# 5 S-curve (PV / EV / AC)
f,a=plt.subplots(figsize=(6.6,3.6)); x=[0,1,2,3]
a.plot(x,[0,9000,18000,27000],"-o",color=P1,lw=2,label="Planned Value (PV)")
a.plot(x,[0,9000,17600,27000],"-s",color="#2E8B57",lw=2,label="Earned Value (EV)")
a.plot(x,[0,9000,19000,28000],"-^",color="#C0392B",lw=2,label="Actual Cost (AC)")
a.axhline(27000,color=GR,ls=":",lw=1); a.text(0.05,27400,"BAC = PKR 27,000",color=GR,fontsize=8)
a.set_xticks(x); a.set_xticklabels(["Start","End Day 1","End Day 2","End Day 3"]); a.set_ylabel("Cumulative cost (PKR)")
a.legend(frameon=False); a.grid(alpha=.25); a.spines[["top","right"]].set_visible(False); save(f,"scurve")

# 6 Risk matrix
f,a=plt.subplots(figsize=(5.6,4.4))
for p in range(1,6):
    for i in range(1,6):
        s=p*i; c="#CDE8D5" if s<=5 else ("#FBE7B0" if s<=11 else "#F4B6AE")
        a.add_patch(Rectangle((i-.5,p-.5),1,1,fc=c,ec="white",lw=2)); a.text(i+.38,p-.38,str(s),fontsize=7,color=GR,ha="right",va="bottom")
cells={}
for r in RISKS: cells.setdefault((r[5],r[4]),[]).append(r[0])
for (i,p),ids in cells.items(): a.text(i,p,"\n".join([", ".join(ids[j:j+2]) for j in range(0,len(ids),2)]),ha="center",va="center",fontweight="bold",color=P1,fontsize=9)
a.set_xlim(.5,5.5); a.set_ylim(.5,5.5); a.set_xticks(range(1,6)); a.set_yticks(range(1,6))
a.set_xlabel("Impact (1 = negligible ... 5 = severe)"); a.set_ylabel("Probability (1 = very low ... 5 = very high)")
a.set_title("Probability-Impact Matrix (score = P x I)",color=P1,fontsize=10); save(f,"riskmatrix")

# 7 Power / Interest
f,a=plt.subplots(figsize=(6,4.6))
a.add_patch(Rectangle((0,5),5,5,fc="#F1E9FA",ec="white")); a.add_patch(Rectangle((5,5),5,5,fc="#DCCBF0",ec="white"))
a.add_patch(Rectangle((0,0),5,5,fc="#F7F4FB",ec="white")); a.add_patch(Rectangle((5,0),5,5,fc="#E9DEF5",ec="white"))
for (x,y,t) in [(2.5,9.5,"KEEP SATISFIED"),(7.5,9.5,"MANAGE CLOSELY"),(2.5,0.4,"MONITOR"),(7.5,0.4,"KEEP INFORMED")]: a.text(x,y,t,ha="center",fontweight="bold",color=GR,fontsize=8.5)
pts={"S1 Instructor / Sponsor":(8.6,9),"S2 Project Manager":(9,7.6),"S3 Students":(8,3),"S4 Admin / Maintenance Office":(6.6,6.4),"S5 HoD, Dept. of CS":(2.6,7.8),"S6 Campus IT office":(3.6,4.1),"S7 Future maintainers":(2.3,1.9)}
for k,(x,y) in pts.items(): a.scatter(x,y,s=70,color=P1,zorder=3); a.text(x,y-.45,k,ha="center",va="top",fontsize=7.6)
a.set_xlim(0,10); a.set_ylim(0,10); a.set_xlabel("Interest in the project  →"); a.set_ylabel("Power / influence  →"); a.set_xticks([]); a.set_yticks([])
a.set_title("Stakeholder Power / Interest Grid",color=P1,fontsize=10); save(f,"powerinterest")

# 8 Kanban board (end of Day 2 checkpoint)
f,a=canvas(8.4,4.4)
cols=[("TO DO",["A12 Integration & seed","A13 Testing & fixes","A14 Evidence capture","A15 PM report","A16 Demo & closure"],"#F4F0F9"),
("IN PROGRESS (WIP limit 2)",["A11 React admin pages (80%)"],"#EADCF7"),
("IN TESTING",[],"#E4EAF7"),
("DONE",["A1-A5 Initiation to setup","A6 Auth backend","A7 Complaints backend","A8 Admin backend","A9 UI layout & auth","A10 Student pages"],"#DDF1E6")]
for i,(h,items,c) in enumerate(cols):
    x=1+i*24.6; a.add_patch(Rectangle((x,4),23,90,fc=c,ec=P3)); box(a,x,86,23,8,h,P1,P1,"white",8,True,0.01)
    for j,it in enumerate(items): box(a,x+1.3,74-j*12.5,20.4,10,it,"white",P3,fs=7.6,r=0.01)
a.text(50,0,"Kanban / sprint board snapshot - end of Day 2 (matches the EVM checkpoint)",ha="center",fontsize=8,color=GR)
save(f,"kanban")

# 9 Architecture + ERD
f,a=canvas(8.2,3.6)
box(a,1,35,22,30,"React 18 SPA\n(Vite)\nStudent & Admin UI",P2,P1,"white",9,True)
box(a,38,35,24,30,"Express.js REST API\nJWT auth · role guard\nvalidation",P1,P1,"white",9,True)
box(a,77,35,22,30,"MongoDB Community\n(local), 4 collections",P3,P1,"#1a1226",9,True)
arrow(a,23,55,38,55); arrow(a,38,45,23,45); arrow(a,62,55,77,55); arrow(a,77,45,62,45)
a.text(30.5,60,"HTTPS/JSON",ha="center",fontsize=7.5,color=GR); a.text(69.5,60,"BSON",ha="center",fontsize=7.5,color=GR)
a.text(50,18,"Module 1: Authentication & Access   |   Module 2: Complaint Submission & Tracking   |   Module 3: Admin Management & Reporting",ha="center",fontsize=8,color=P1,fontweight="bold")
a.text(50,8,"Roles: Student, Administrator (2)   ·   No AI, no external API, no cloud service, no payment gateway",ha="center",fontsize=8,color=GR)
save(f,"arch")
f,a=canvas(8.2,4.4)
T={"users":(2,88,["_id / numeric id","full_name, reg_no","email (unique)","password_hash","role (student|admin)","created_at"]),
"categories":(2,30,["_id / numeric id","name (unique)"]),
"complaints":(38,88,["_id / numeric id","student_id, category_id","title, description, location","priority (L|M|H)","status (4 values)","history[] embedded","created_at / updated_at"]),
"_counters":(72,88,["_id (sequence name)","seq (next numeric id)","internal counters"])}
for n,(x,y,fl) in T.items():
    box(a,x,y,27,6,n,P1,P1,"white",9,True,0.005)
    a.add_patch(Rectangle((x,y-len(fl)*5.2),27,len(fl)*5.2,fc="white",ec=P1,lw=1.1))
    for j,t in enumerate(fl): a.text(x+1.5,y-2.6-j*5.2,t,fontsize=7.8,va="center",color="#1a1226")
arrow(a,38,80,29,80); arrow(a,38,70,29,25)
a.text(33.5,82,"student_id",fontsize=7.2,color=GR,ha="center"); a.text(33,48,"category_id",fontsize=7.2,color=GR,ha="center")
a.text(50,3,"Four MongoDB collections: users, categories, complaints (with embedded history), and internal counters.",ha="center",fontsize=8,color=GR)
save(f,"erd")
print("charts ok")
