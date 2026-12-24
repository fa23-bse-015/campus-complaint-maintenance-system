# Single source of truth for all numbers used in the report (schedule, cost, EVM, risk)
RATE = 1000  # PKR per hour (blended notional labour rate)
# id, name, hours, predecessors, role
ACT = [
 ("A1","Project initiation & charter",1.0,"-","Project Manager"),
 ("A2","Requirements gathering & scope definition",1.5,"A1","Business Analyst"),
 ("A3","Planning (WBS, schedule, risk, quality plans)",1.0,"A2","Project Manager"),
 ("A4","System & database design (ERD, UI flow)",1.5,"A2","System Designer"),
 ("A5","Environment & project setup",1.0,"A4","Developer"),
 ("A6","Module 1 backend: Authentication & access",2.0,"A5","Developer"),
 ("A7","Module 2 backend: Complaint submission & tracking",1.5,"A6","Developer"),
 ("A8","Module 3 backend: Admin management & summary",1.5,"A6","Developer"),
 ("A9","React UI: layout & authentication pages",1.5,"A5","Developer"),
 ("A10","React UI: student pages",1.5,"A7, A9","Developer"),
 ("A11","React UI: administrator pages",2.0,"A8, A9","Developer"),
 ("A12","Integration & demo data seeding",1.0,"A10, A11","Developer"),
 ("A13","Testing & defect fixing",1.5,"A12","QA Tester"),
 ("A14","Evidence capture (screenshots, DB export)",0.5,"A13","QA Tester"),
 ("A15","Project management report completion",3.0,"A3, A14","Project Manager"),
 ("A16","Final review, demo preparation & closure",2.0,"A15","Project Manager"),
]
def schedule():
    t=0; out=[]
    for a in ACT:
        out.append((a[0],a[1],a[2],t,t+a[2],a[3],a[4])); t+=a[2]
    return out
NONLABOUR=[("Laptop usage allocation (3 days)",1500),("Electricity & internet (3 days)",1000),("Printing, PDF & submission media",500)]
LABOUR=sum(a[2] for a in ACT)*RATE            # 24,000
NONL=sum(x[1] for x in NONLABOUR)               # 3,000
BAC=LABOUR+NONL                                  # 27,000
RISKS=[ # id, title, P(prob), impact PKR, P-score, I-score
 ("R1","Effort under-estimation causes schedule slip",0.35,3000,3,4),
 ("R2","Integration defects between React UI and API",0.30,2000,3,3),
 ("R3","Laptop failure or loss of source code",0.10,5000,1,5),
 ("R4","Scope creep beyond approved limits",0.30,2000,3,4),
 ("R5","Power or internet outage during the 3 days",0.15,1000,2,2),
 ("R6","Package or local MongoDB setup failure",0.10,1500,1,3),
 ("R7","Key team member unavailable (illness)",0.05,6000,1,5),
 ("R8","Weak authentication / security flaw",0.10,1000,1,3),
]
EMV=sum(r[2]*r[3] for r in RISKS)               # 3,450
CONT=round(EMV)                                  # contingency reserve
BASELINE=BAC+CONT                                # cost baseline 30,450
MR=1500                                          # management reserve
BUDGET=BASELINE+MR                               # 31,950
# EVM at end of Day 2 checkpoint
PV,EV,AC=18000,17600,19000
