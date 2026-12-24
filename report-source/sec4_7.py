from rl import *
from pm_data import *

def fm(x): return "{:,.0f}".format(x)

def s4():
    f=[PageBreak(),h1("4. Project Cost Management"),h2("4.1 Estimate Project Development Costs"),
    p("Costs were estimated bottom-up from the activity list. Labour is valued at a notional blended rate of PKR %s per hour (the project is an academic exercise, so labour is a notional cost used for management purposes). Non-labour costs are the allocated use of existing equipment and utilities."%fm(RATE))]
    rows=[(a[0],a[1],"%g"%a[2],fm(a[2]*RATE)) for a in ACT]+[("","<b>Total labour</b>","<b>24</b>","<b>%s</b>"%fm(LABOUR))]
    f+=table("Labour cost estimate (PKR)",["ID","Activity","Hours","Cost"],rows,[.08,.64,.12,.16],center=(0,2),)
    f+=table("Non-labour cost estimate (PKR)",["Item","Cost"],[(n,fm(c)) for n,c in NONLABOUR]+[("<b>Total non-labour</b>","<b>%s</b>"%fm(NONL))],[.8,.2],center=(1,))
    f+=[p("Software costs are PKR 0 because every tool and library is open source. The <b>Budget at Completion (BAC)</b> is therefore PKR %s + PKR %s = <b>PKR %s</b>."%(fm(LABOUR),fm(NONL),fm(BAC))),
        h2("4.2 Project Budget")]
    f+=table("Time-phased budget (PKR)",["Item","Day 1","Day 2","Day 3","Total"],[
     ("Labour","8,000","8,000","8,000","24,000"),("Non-labour","1,000","1,000","1,000","3,000"),
     ("<b>Planned value per day</b>","<b>9,000</b>","<b>9,000</b>","<b>9,000</b>","<b>27,000</b>"),("<b>Cumulative PV</b>","9,000","18,000","27,000","27,000")],[.34,.15,.15,.15,.21],center=(1,2,3,4))
    f+=[h2("4.3 Contingency and Management Reserves"),
    p("<b>Contingency reserve</b> covers identified risks ('known unknowns') and is controlled by the project manager. It is calculated as the total Expected Monetary Value (EMV) of the eight risks in the risk register (Section 6.4). <b>Management reserve</b> covers unidentified risks ('unknown unknowns'); it is set at about 5% of the cost baseline and may only be released with sponsor approval.")]
    f+=table("Budget build-up (PKR)",["Component","Amount","Basis"],[
     ("Activity cost estimate (BAC)",fm(BAC),"Bottom-up estimate"),("Contingency reserve",fm(CONT),"Sum of risk EMVs (Table in 6.4)"),
     ("<b>Cost baseline</b>","<b>%s</b>"%fm(BASELINE),"BAC + contingency"),("Management reserve",fm(MR),"About 5% of cost baseline"),
     ("<b>Project budget</b>","<b>%s</b>"%fm(BUDGET),"Cost baseline + management reserve")],[.4,.2,.4],center=(1,))
    f+=[h2("4.4 Cost Control"),
    bullets(["The project manager records actual hours and expenses daily and compares them with the baseline (earned value tracking).",
     "Cost Performance Index (CPI) below 0.95 triggers a review; contingency is released only for risks listed in the register.",
     "Spending beyond the cost baseline needs management-reserve approval from the sponsor through integrated change control.",
     "Forecasts (EAC, ETC, TCPI) are recalculated at each checkpoint; if CPI stays low the plan is adjusted by dropping Could-have features.",
     "Free and open-source tools are used throughout, and no paid service is permitted by the project limitations."]),
    h2("4.5 Earned Value Management (EVM) Example"),
    p("The example below is the status at the <b>end of Day 2</b>. Planned work: activities A1-A11 (PV = PKR %s). Actual position: A1-A10 are complete and A11 (React admin pages) is 80%% complete, so EV = 14,000 (A1-A10 labour) + 1,600 (80%% of A11's PKR 2,000) + 2,000 (non-labour) = PKR %s. Day 2 took 9 working hours instead of 8, so AC = 17,000 labour + 2,000 non-labour = PKR %s."%(fm(PV),fm(EV),fm(AC)))]
    cpi=EV/AC; spi=EV/PV; eac=BAC/cpi; tcpi=(BAC-EV)/(BAC-AC)
    f+=table("EVM calculation at the end of Day 2 (PKR)",["Measure","Formula","Calculation","Result"],[
     ("Planned Value (PV)","Budgeted cost of work scheduled","Activities A1-A11 plus 2/3 of non-labour",fm(PV)),
     ("Earned Value (EV)","Budgeted cost of work performed","14,000 + 1,600 + 2,000",fm(EV)),
     ("Actual Cost (AC)","Actual cost of work performed","17 h x 1,000 + 2,000",fm(AC)),
     ("Cost Variance (CV)","EV - AC","17,600 - 19,000",fm(EV-AC)),
     ("Schedule Variance (SV)","EV - PV","17,600 - 18,000",fm(EV-PV)),
     ("Cost Performance Index (CPI)","EV / AC","17,600 / 19,000","%.2f"%cpi),
     ("Schedule Performance Index (SPI)","EV / PV","17,600 / 18,000","%.2f"%spi),
     ("Estimate at Completion (EAC)","BAC / CPI","27,000 / %.3f"%cpi,fm(eac)),
     ("Estimate to Complete (ETC)","EAC - AC","%s - 19,000"%fm(eac),fm(eac-AC)),
     ("Variance at Completion (VAC)","BAC - EAC","27,000 - %s"%fm(eac),fm(BAC-eac)),
     ("To-Complete Performance Index","(BAC - EV) / (BAC - AC)","9,400 / 8,000","%.2f"%tcpi)],[.28,.27,.27,.18],center=(3,))
    f+=[p("<b>Interpretation:</b> CPI = %.2f means the project earns PKR 0.93 of value for every PKR 1 spent (slightly over budget); SPI = %.2f means it is about 2%% behind schedule. The forecast overrun of PKR %s is well inside the contingency reserve of PKR %s, so no management reserve is needed. Corrective action: protect the one-hour buffer in A16 and keep the Day 3 plan unchanged."%(cpi,spi,fm(eac-BAC),fm(CONT))),
        fig("fig/scurve.png","S-curve: planned value, earned value and actual cost (cumulative)",FW*.75)]
    return f

def s5():
    f=[PageBreak(),h1("5. Project Quality Management"),h2("5.1 Project Quality Standards"),
    p("The quality standards follow the product-quality model of <b>ISO/IEC 25010</b> and are made measurable so they can be verified by testing and review.")]
    f+=table("Quality standards and targets",["Characteristic","Standard / target","Verification"],[
     ("Functional suitability","100% of Must requirements (FR-01 to FR-11) implemented and working","Requirement-to-test traceability; demo"),
     ("Reliability","No data loss; status update and history written in one transaction","API tests TC-07, TC-09"),
     ("Security","bcrypt password hashing; JWT; role guard on all admin endpoints","Tests TC-04, TC-05"),
     ("Usability","Clear labels, validation messages, responsive layout","Manual UI tests TC-10 to TC-12"),
     ("Performance efficiency","API response under 500 ms for 1,000 complaints","Observation during testing"),
     ("Maintainability","Three modules, consistent naming, automated test suite","Code review checklist"),
     ("Process standard","Definition of Done: coded, validated, tested, reviewed, evidence saved","Daily review")],[.24,.46,.30])
    f+=[h2("5.2 Quality Assurance Plan"),p("Quality assurance focuses on the processes that prevent defects.")]
    f+=table("Quality assurance activities",["Activity","Description","When"],[
     ("Requirement review","Each requirement is checked for clarity and testability before design","Day 1"),
     ("Design review","ERD and API design are checked against the 5-table, 3-module and 2-role limits","Day 1"),
     ("Coding standards","Consistent naming, input validation on every endpoint, no hard-coded credentials in the UI","Day 1-2"),
     ("Definition of Done checklist","Applied to every activity before it is marked Done on the Kanban board","Daily"),
     ("Process audit","Project manager checks that the plan is followed: time-boxes, WIP limit, change log","End of each day"),
     ("Limitations audit","Verify modules, roles, tables, database type and absence of AI/external services","Day 2 and Day 3")],[.25,.55,.2])
    f+=[h2("5.3 Quality Control Plan"),p("Quality control inspects the product to find defects. The existing UI and functions remain the same after the database migration; the test cases below still need a MongoDB-backed regression run before the migrated build is presented as verified.")]
    f+=table("Quality control activities",["Item controlled","Technique","Tool","Acceptance"],[
     ("API behaviour","Automated API regression tests (9 cases)","Node.js test runner","Run against MongoDB before demo"),
     ("User interface","Manual functional and validation tests (3 cases)","Browser","Recheck after DB migration"),
     ("Data integrity","Check embedded status history after each update","MongoDB documents / API response","History entry per change"),
     ("Code","Self-review against checklist","Editor","No open critical defect"),
     ("Defects","Defect log with severity; fix and re-test","Log in report","Critical = 0 at demo")],[.2,.34,.24,.22])
    f+=[h2("5.4 Test Cases"),
    p("Twelve regression test cases are defined: nine automated API tests (TC-01 to TC-09) and three manual user-interface tests (TC-10 to TC-12). Six cases are <b>negative</b> tests (marked N). Their pre-migration baseline and the MongoDB rerun status are recorded in Section 12.5.")]
    f+=table("Test cases",["ID","Type","Test case (input / action)","Expected result"],[
     ("TC-01","Positive","Register a student, then log in; log in as administrator","201 on register, 200 on login; admin role returned"),
     ("TC-02","Positive","Student submits a complaint (category, title, location, description, priority)","201; complaint saved with status Pending"),
     ("TC-03","<b>Negative</b>","Submit a complaint with empty title and a 3-character description","400 validation error; nothing saved"),
     ("TC-04","<b>Negative</b>","Log in with a wrong password","401 Invalid email or password"),
     ("TC-05","<b>Negative</b>","Student calls an admin endpoint; request without a token","403 Access denied; 401 Authentication required"),
     ("TC-06","Positive","Admin lists all complaints and filters by status Resolved","200; all complaints listed; filter returns correct subset"),
     ("TC-07","Positive","Admin changes status to In Progress with remarks","200; status updated; history has 2 entries"),
     ("TC-08","<b>Negative</b>","Admin sends invalid status value 'Done!!'","400 Invalid status value"),
     ("TC-09","Positive","Admin requests the complaint summary","200; totals and per-status counts are correct"),
     ("TC-10","<b>Negative</b> (UI)","Submit the empty complaint form in the browser","Red validation message shown; no complaint created"),
     ("TC-11","<b>Negative</b> (UI)","Sign in with a wrong password in the browser","Error banner 'Invalid email or password'"),
     ("TC-12","Positive (UI)","Sign in as student and as administrator","Student sees 3 student menu items; admin sees 2 admin menu items")],[.08,.14,.46,.32],center=(0,1))
    f+=[h2("5.5 Prioritization Matrix"),
    p("A weighted prioritization matrix decides the order in which features are tested and, if time runs short, which are protected. Criteria and weights: <b>Risk if it fails (40%)</b>, <b>Business value (30%)</b>, <b>Complexity (20%)</b> and <b>Frequency of use (10%)</b>. Each item is scored 1 (low) to 5 (high).")]
    items=[("Authentication &amp; role access",5,5,4,5),("Complaint submission",4,5,3,5),("Admin status update",4,5,3,4),("Complaint summary",3,4,3,3),
           ("Search and filter",2,4,2,4),("Status history (AF-1)",2,3,2,3),("CSV export (AF-2)",1,2,1,1)]
    sc=sorted([(n,r,b,c,fq,0.4*r+0.3*b+0.2*c+0.1*fq) for n,r,b,c,fq in items],key=lambda x:-x[5])
    f+=table("Weighted prioritization matrix",["Rank","Feature / test area","Risk (0.4)","Value (0.3)","Complexity (0.2)","Frequency (0.1)","Weighted score"],
             [(i+1,n,r,b,c,fq,"<b>%.2f</b>"%s) for i,(n,r,b,c,fq,s) in enumerate(sc)],[.08,.30,.11,.12,.14,.13,.12],center=(0,2,3,4,5,6))
    f+=[p("The highest-scoring areas (authentication, complaint submission and status update) are built and tested first; AF-2 is the first item to drop if the schedule is threatened.")]
    return f

def s6():
    f=[PageBreak(),h1("6. Project Risk Management"),h2("6.1 Risk Identification"),
    p("Risks were identified by brainstorming, review of the limitations and constraints, and lessons from earlier course projects. Eight risks were recorded (the paper requires at least five).")]
    lvl=lambda s:"High" if s>=12 else ("Medium" if s>=6 else "Low")
    resp={"R1":("Mitigate","Add 1-hour buffer; time-box tasks; build Must items first","Owner: PM"),"R2":("Mitigate","Define API contract on Day 1; test API before UI; integration time in A12","Owner: Developer"),
      "R3":("Mitigate","Git commits every hour; copy of project on USB drive","Owner: Developer"),"R4":("Avoid","Limitations checklist; change-request screening; extras capped at 2","Owner: PM"),
      "R5":("Accept / contingency","Work offline (no cloud dependency); laptop battery; mobile hotspot","Owner: PM"),"R6":("Avoid","Install Node.js and MongoDB Community Server; install npm packages and keep package-lock plus JSON seed file","Owner: Developer"),
      "R7":("Transfer / contingency","Instructor informed early; plan keeps 1-hour buffer; modular documentation","Owner: PM"),"R8":("Mitigate","bcrypt, JWT, role guard, input validation; negative tests","Owner: QA Tester")}
    f+=[h2("6.2 Risk Register")]
    f+=table("Risk register",["ID","Risk","P","I","Score","Level","Response strategy","Planned response","Owner"],
      [(r[0],r[1],r[4],r[5],r[4]*r[5],lvl(r[4]*r[5]),resp[r[0]][0],resp[r[0]][1],resp[r[0]][2].replace("Owner: ","")) for r in RISKS],
      [.05,.19,.04,.04,.08,.09,.11,.28,.12],center=(0,2,3,4,5),fs=8.2)
    f+=[h2("6.3 Qualitative Risk Analysis"),
    p("Each risk is rated for probability (P) and impact (I) on a 1-5 scale. Probability: 1 = up to 10%, 2 = 11-25%, 3 = 26-40%, 4 = 41-60%, 5 = above 60%. Impact: 1 = negligible, 3 = moderate (about half a day of rework or a minor marks penalty), 5 = severe (project failure). Score = P x I; Low = 1-5, Medium = 6-11, High = 12-25."),
    fig("fig/riskmatrix.png","Probability-impact matrix with the eight identified risks",FW*.68),
    p("Two risks are rated <b>High</b> (R1 effort under-estimation and R4 scope creep) and receive priority attention; R2 is Medium; the remaining risks are Low but have low-cost responses.")]
    f+=[h2("6.4 Quantitative Risk Analysis")]
    f+=table("Expected Monetary Value (EMV) of the risks (PKR)",["ID","Risk","Probability","Cost impact","EMV = P x impact"],
      [(r[0],r[1],"%d%%"%round(r[2]*100),fm(r[3]),fm(r[2]*r[3])) for r in RISKS]+[("","<b>Total EMV = contingency reserve</b>","","","<b>%s</b>"%fm(EMV))],[.07,.46,.14,.15,.18],center=(0,2,3,4))
    f+=[h3("Detailed analysis of the major risk R1 - effort under-estimation"),
    p("If the work takes longer than estimated, an overrun of about 3 hours is expected (12.5% of the 24-hour schedule), costing 3 x PKR 1,000 = PKR 3,000. With a probability of 35%, <b>EMV(R1) = 0.35 x 3,000 = PKR 1,050</b> and the expected delay is 0.35 x 3 = 1.05 hours. A decision-tree comparison of two options is shown below.")]
    f+=table("Decision analysis for R1 (expected monetary value, PKR)",["Option","Probability of overrun","Expected overrun cost","Cost of option","Expected total cost"],[
     ("A: No mitigation","35%","0.35 x 3,000 = 1,050","0","1,050"),
     ("B: Protect a 1-hour buffer and time-box tasks","15%","0.15 x 3,000 = 450","500","<b>950</b>")],[.34,.16,.2,.12,.18],center=(1,2,3,4))
    f+=[p("Option B has the lower expected cost (PKR 950 against PKR 1,050) and also reduces the expected delay to 0.45 hours, so it is selected. A sensitivity check shows the decision is unchanged unless the overrun probability under Option A falls below about 32%.")]
    f+=[h2("6.5 Risk Response Strategies")]
    f+=table("Response strategies",["Strategy","Meaning","Applied to"],[
     ("Avoid","Change the plan so the risk cannot occur","R4 (limitations checklist), R6 (early installation)"),
     ("Mitigate","Reduce probability or impact","R1, R2, R3, R8"),
     ("Transfer","Shift the impact to a third party","R7 (instructor informed so deadline relief can be requested)"),
     ("Accept (active)","Accept and use contingency if it occurs","R5 (power / internet outage)"),
     ("Contingency plan","Pre-defined action if a trigger occurs","If SPI < 0.85: drop AF-2, then AF-1. If the laptop fails: restore from Git and USB copy"),
     ("Fallback plan","Used if the response fails","Use a lab computer and the repository copy to rebuild and demonstrate")],[.18,.34,.48])
    f+=[h2("6.6 Risk Monitoring"),
    bullets(["The risk register is reviewed in the daily progress review; probability and impact are re-scored and new risks are added.",
     "Trigger conditions are tracked: SPI &lt; 0.90 (R1), failing integration test (R2), uncommitted work older than 1 hour (R3), a change request (R4).",
     "Contingency use is recorded against the reserve (PKR 3,450) and reported in the progress report.",
     "Risk audits at the end of Day 1 and Day 2 confirm that responses are effective; residual and secondary risks are recorded.",
     "Closed risks are archived and lessons learned are recorded for project closure."])]
    return f

def s7():
    f=[PageBreak(),h1("7. Project Human Resource Management"),h2("7.1 Project Team Roles")]
    f+=table("Roles and responsibilities",["Role","Key responsibilities","Authority"],[
     ("Project Manager","Plans, tracks and reports; manages scope, risks, stakeholders; accountable for delivery","Approves task assignment, uses contingency reserve"),
     ("Business Analyst / Scrum Master","Maintains requirements and backlog; runs daily review; removes impediments","Prioritises backlog within approved scope"),
     ("System Designer / Developer","ERD, API and UI design; implements the three modules and React UI","Technical decisions inside the limits"),
     ("QA Tester","Prepares and executes tests; logs and verifies defects","Can block a task from Done"),
     ("Documentation Lead","Report, evidence, database export, demo script","Owns document quality"),
     ("Sponsor (Instructor)","Approves scope, accepts deliverables","Final approval; releases management reserve")],[.25,.5,.25],bold0=True)
    f+=[h2("7.2 Responsibility Assignment Matrix (RACI)"),
    p("R = Responsible, A = Accountable, C = Consulted, I = Informed. Columns: PM = Project Manager, BA = Business Analyst/Scrum Master, DEV = Designer/Developer, QA = QA Tester, DOC = Documentation Lead, SP = Sponsor.")]
    f+=table("RACI matrix",["Activity / deliverable","PM","BA","DEV","QA","DOC","SP"],[
     ("Project charter and approval","A/R","C","I","I","I","A"),("Requirements and scope statement","A","R","C","C","I","C"),
     ("WBS, schedule, budget, risk plan","A/R","C","C","I","I","I"),("System and database design","A","C","R","C","I","I"),
     ("Backend modules 1-3","A","I","R","C","I","I"),("React user interface","A","C","R","C","I","I"),
     ("Test cases and execution","A","I","C","R","I","I"),("Defect fixing","A","I","R","C","I","I"),
     ("Project management report","A","C","C","C","R","I"),("Progress reports","R/A","C","C","C","C","I"),
     ("Change requests","R","C","C","C","I","A"),("Final demonstration and closure","A/R","C","R","C","R","A")],[.37,.09,.09,.09,.09,.09,.18],center=(1,2,3,4,5,6))
    f+=[h2("7.3 Resource Acquisition"),
    p("The project team is assigned by the course: the student acts as project manager and team member, and the instructor acts as sponsor. No recruitment or contracting is needed. Physical resources (laptop, electricity, internet) are already available, and software resources are acquired free of charge from open-source repositories on Day 1 (activity A5) to avoid installation problems later. If the team is enlarged, additional members would be pre-assigned by the instructor and onboarded with the project plan and coding standards.")]
    f+=[h2("7.4 Team Development and Management"),
    bullets(["<b>Team development:</b> following Tuckman's stages (forming, storming, norming, performing), the short 3-day project moves quickly: Day 1 aligns roles and standards, Days 2-3 focus on performing.",
     "<b>Skills:</b> required skills (React, Node.js/Express, database fundamentals, testing, documentation) are matched to roles; learning needs are handled with time-boxed research inside the activity estimate.",
     "<b>Management:</b> daily plan with time-boxes, a Kanban board with a WIP limit of two, and end-of-day review of performance against the plan.",
     "<b>Recognition and well-being:</b> milestones (M1-M3) are acknowledged; 8-hour days with a one-hour break protect productivity and avoid burnout.",
     "<b>Evaluation:</b> performance is judged using SPI, CPI and the defect log, and lessons are captured at closure."])
    ,h2("7.5 Conflict Handling")]
    f+=[p("Likely sources of conflict are competing priorities (features versus time), schedule pressure, technical choices, and differences between the sponsor's expectations and the delivered scope. Conflicts are handled with the Thomas-Kilmann approaches, preferring collaboration/problem solving:")]
    f+=table("Conflict handling approach",["Situation","Approach","Action"],[
     ("Feature versus schedule","Problem solving","Use the prioritization matrix and MoSCoW to decide what to keep"),
     ("Technical disagreement","Compromise / problem solving","Evaluate options against the limitations and choose the simplest compliant design"),
     ("Sponsor expectation differs from scope","Collaborate, then escalate","Clarify the requirement, log a change request, obtain written approval"),
     ("Time conflict between tasks","Withdraw / smooth","Defer non-critical work to the buffer")],[.3,.25,.45])
    f+=[p("Escalation path: project manager (resolve within the day) -> course instructor (final decision). All decisions are recorded in the change log.")]
    return f
