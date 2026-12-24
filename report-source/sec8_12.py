import re
from rl import *
from pm_data import *
fm=lambda x:"{:,.0f}".format(x)

def s8():
    f=[PageBreak(),h1("8. Project Communications Management"),h2("8.1 Communication Management Plan")]
    f+=table("Communication management plan",["Information","Audience","Method / medium","Frequency","Owner"],[
     ("Project charter and scope","Sponsor","Document, face-to-face approval","Once (Day 1)","PM"),
     ("Daily progress review","Project team / PM","Kanban board and progress log","Twice daily (midday, end of day)","PM"),
     ("Progress report","Sponsor (instructor)","Written report (Section 8.4)","End of Day 1 and Day 2","PM"),
     ("Change requests","Sponsor","Change request form","As needed","PM"),
     ("Risk status","PM / Sponsor","Risk register review","Daily","PM"),
     ("Test results","Sponsor","Test report and screenshots","Day 3","QA Tester"),
     ("Final report and demonstration","Sponsor, department","PDF report, live demo","End of Day 3","PM")],[.22,.19,.26,.19,.14])
    f+=[h2("8.2 Stakeholders and Communication Requirements")]
    f+=table("Stakeholder communication requirements",["Stakeholder","Information needed","Preferred format","Timing"],[
     ("Mr. Bilal Shabbir Qaisar (sponsor)","Scope, status vs plan, risks, evidence of limitation compliance","Formal report; demonstration","Daily summary; final demo"),
     ("Students (end users)","What can be reported and how to track a complaint","Application interface and help text","At release"),
     ("Admin / maintenance office","How to view, filter, update and summarise complaints","Demonstration of admin pages","At release"),
     ("Head of Department","Outcome and benefits","Short summary","At closure"),
     ("Campus IT office","Runtime requirements (Node.js, local database)","Technical note","At closure")],[.24,.34,.24,.18])
    f+=[h2("8.3 Communicating Project Progress"),
    bullets(["A visible Kanban board (To Do, In Progress, In Testing, Done) is updated after every task.","Progress is measured with percent complete, hours spent, SPI and CPI and recorded in a daily log.",
     "Short written progress reports go to the sponsor at the end of Days 1 and 2; the final report is the PDF submission.","Issues and decisions are recorded in the change and risk logs so that nothing depends on memory."]),
    h2("8.4 Sample Progress Report")]
    f+=kv("Progress report - end of Day 2",[("Project / reporting period","CCMS - Day 2 (hours 8-16 of 24)"),("Prepared by / for","Amna Khan (Project Manager) / Mr. Bilal Shabbir Qaisar"),
     ("Overall status","<b>Amber</b> - slightly behind schedule and over budget, within reserves"),
     ("Completed","A7 complaints API, A8 admin API, A9 UI layout and authentication, A10 student pages; A11 admin pages 80%"),
     ("Planned for Day 3","Finish A11; A12 integration; A13 testing; A14 evidence; A15 report; A16 demo preparation"),
     ("Schedule","Planned 18,000 vs earned 17,600 -> SPI = 0.98 (about 2% behind)"),
     ("Cost","Earned 17,600 vs actual 19,000 -> CPI = 0.93; forecast EAC PKR 29,149 (within contingency)"),
     ("Quality","9 API tests prepared and passing; 0 critical defects open"),
     ("Risks / issues","R1 (effort) triggered: admin UI took 1 hour over estimate; response: buffer in A16 protected"),
     ("Changes","CR-01 approved (AF-2 CSV export); CR-02 and CR-03 rejected (see Section 12.3)"),
     ("Help needed","None")])
    return f

def s9():
    f=[PageBreak(),h1("9. Project Stakeholder Management"),h2("9.1 Stakeholder Identification")]
    f+=[p("Seven stakeholders were identified (the paper requires at least five). Power and interest are rated Low, Medium or High.")]
    f+=[h2("9.2 Stakeholder Register")]
    f+=table("Stakeholder register",["ID","Stakeholder","Role in project","Main expectation","Power","Interest","Current / desired engagement"],[
     ("S1","Mr. Bilal Shabbir Qaisar","Sponsor, evaluator","Compliant, well-managed project and report","High","High","Supportive / Leading"),
     ("S2","Amna Khan","Project manager and team","Successful delivery and learning","High","High","Leading / Leading"),
     ("S3","Students","End users","Easy complaint submission and visible status","Low","High","Neutral / Supportive"),
     ("S4","Admin / maintenance office","End users (Administrator role)","Clear list of complaints and a summary","Medium","High","Neutral / Supportive"),
     ("S5","Head of Department, Dept. of CS","Oversight","Academic quality of student projects","High","Low","Unaware / Neutral"),
     ("S6","Campus IT office","Infrastructure support","No security or network issues","Medium","Medium","Neutral / Neutral"),
     ("S7","Future maintainers / juniors","Reuse of code and report","Readable, documented project","Low","Low","Unaware / Neutral")],[.05,.17,.16,.24,.08,.08,.22],center=(0,4,5),fs=8.4)
    f+=[h2("9.3 Power / Interest Analysis"),fig("fig/powerinterest.png","Power / interest grid of the CCMS stakeholders",FW*.72)]
    f+=table("Strategy by quadrant",["Quadrant","Stakeholders","Strategy"],[
     ("Manage closely (high power, high interest)","S1, S2","Daily involvement; written progress reports; early approval of scope and changes"),
     ("Keep satisfied (high power, low interest)","S5","Short summary at closure; highlight compliance and results"),
     ("Keep informed (low power, high interest)","S3, S4 (S4 sits between quadrants)","Involve in demonstration; explain the workflow and status meanings"),
     ("Monitor (low power, low interest)","S6, S7","Minimal effort; share the technical note and documentation")],[.3,.25,.45])
    f+=[h2("9.4 Stakeholder Engagement and Monitoring"),
    bullets(["<b>Engagement:</b> the sponsor approves scope on Day 1 and reviews progress; end-user needs are captured as requirements and confirmed during the demonstration.",
     "<b>Engagement assessment matrix:</b> current and desired levels (Table 14) are compared; gaps for S5 and S4 are closed by the final summary and demo.",
     "<b>Monitoring:</b> the stakeholder register is reviewed at the end of each day; feedback from the sponsor is logged and turned into change requests where needed.",
     "<b>Expectation management:</b> the limitations are restated whenever a feature request would breach them."])]
    return f

def s10():
    f=[PageBreak(),h1("10. Project Procurement Management"),h2("10.1 Required Hardware, Software and Development Resources")]
    f+=table("Resources required",["Resource","Purpose","Already available?","Cost"],[
     ("Laptop with 8 GB RAM","Development, testing, demonstration","Yes (student owned)","PKR 0 (usage allocation PKR 1,500)"),
     ("Node.js 20.19+ and npm","Runtime and package manager","Free download","PKR 0"),
     ("Visual Studio Code, Git","Editor and version control","Free download","PKR 0"),
     ("React, Vite, React Router","User interface","Open source (npm)","PKR 0"),
     ("Express, mongodb, bcryptjs, jsonwebtoken","Server, database driver, security","Open source (npm)","PKR 0"),
     ("MongoDB Community Server","Local database server","Free download","PKR 0"),
     ("Printing and PDF submission","Deliverable","Existing","PKR 500")],[.34,.28,.2,.18])
    f+=[h2("10.2 Is Procurement Required?"),
    p("<b>No external procurement is required.</b> A make-or-buy analysis shows that everything needed is already owned or available free of charge under open-source licences, and the project limitations explicitly forbid paid external services, cloud platforms and external APIs. The only costs are the small allocation for utilities and printing already included in the budget (PKR 3,000).")]
    f+=[h2("10.3 Simple Procurement Plan")]
    f+=table("Procurement plan",["Item","Make / buy / acquire","Source","Contract type","Lead time","Approval"],[
     ("Development tools","Acquire (free)","Official websites","None (open-source licence)","Day 1 morning","PM"),
     ("npm libraries","Acquire (free)","npm registry","MIT / open-source licences","Day 1 (A5)","PM"),
     ("Laptop and utilities","Use existing","Student","None","Immediate","PM"),
     ("Printing / PDF","Buy locally if hard copy is requested","Local print shop","Cash purchase (PKR 500)","Day 3","PM")],[.18,.2,.16,.22,.12,.12],fs=8.6)
    f+=[h2("10.4 Possible Vendors and Selection Criteria"),
    p("Technology selection is limited to database choices. The database was selected with a weighted scoring model: Cost 30%, compliance with project limitations (local, no cloud) 30%, setup effort 25%, and suitability for the four MongoDB collections 15%. Scores are 1-5.")]
    opts=[("MongoDB Community (local server)",5,5,4,5),("SQLite (file database)",5,5,5,3),("MongoDB Atlas (cloud)",3,1,3,5)]
    f+=table("Database selection (weighted)",["Option","Cost (0.30)","Compliance (0.30)","Setup (0.25)","Suitability (0.15)","Weighted score"],
      [(n,a,b,c,d,"<b>%.2f</b>"%(.3*a+.3*b+.25*c+.15*d)) for n,a,b,c,d in opts],[.3,.14,.17,.13,.14,.12],center=(1,2,3,4,5))
    f+=[p("MongoDB Community Server running locally scores highest: it is free, runs on the student's computer with no cloud dependency, and stores each complaint with its status history in one document. The four collections are users, categories, complaints and internal ID counters. React and Express were selected for the same reasons (free, widely used, no external service).")]
    return f

def s11():
    f=[PageBreak(),h1("11. Agile Project Management"),h2("11.1 Selected Approach: Scrumban"),
    p("<b>Scrumban</b> is selected: a single three-day sprint with a sprint goal and daily reviews (from Scrum) combined with a Kanban board, visual workflow and WIP limits (from Kanban).")]
    f+=[h2("11.2 Why Scrumban Was Selected")]
    f+=[bullets(["<b>Fixed time-box:</b> the 3-day deadline is exactly a very short sprint, so a time-boxed sprint goal fits naturally.",
     "<b>One-person team:</b> full Scrum ceremonies (planning, review, retrospective with several roles) are heavy; Kanban's lightweight board and WIP limit are enough.",
     "<b>Flow and limits:</b> a WIP limit of two prevents context switching and exposes bottlenecks quickly.",
     "<b>Changing detail:</b> the backlog can be re-ordered daily without breaking the plan, while the scope limits stay fixed.",
     "<b>Why not pure Scrum or pure Kanban:</b> Scrum needs sprint roles and events that do not fit one person; pure Kanban lacks a sprint goal and time-box."])]
    f+=[h2("11.3 Three-Day Sprint and Task Board"),p("<b>Sprint goal:</b> deliver a tested CCMS with three modules and two roles, and the complete project management report, by the end of Day 3.")]
    f+=table("Sprint backlog (user stories)",["Day","Story / task","Estimate (h)","Priority"],[
     ("1","As a PM, I need a charter, scope, WBS, schedule and risk plan (A1-A3)","3.5","Must"),
     ("1","As a developer, I need an ERD and the project skeleton (A4-A5)","2.5","Must"),
     ("1","As a user, I need to register and sign in with roles (A6)","2.0","Must"),
     ("2","As a student, I need to submit and track complaints (A7, A9, A10)","4.5","Must"),
     ("2","As an administrator, I need to view, filter, update and summarise complaints (A8, A11)","3.5","Must"),
     ("3","As a team, we need an integrated and tested system (A12, A13)","2.5","Must"),
     ("3","As a student, I need evidence and the report (A14, A15)","3.5","Must"),
     ("3","As a presenter, I need a demonstration and closure (A16)","2.0","Must")],[.07,.69,.12,.12],center=(0,2,3))
    f+=[fig("fig/kanban.png","Scrumban task board at the end of Day 2 (WIP limit of two in progress)",FW*.95),
    h2("11.4 Agile Mindset and Servant Leadership"),
    p("The Agile mindset values individuals and interactions, working software, collaboration and responding to change (Agile Manifesto). In CCMS it means: delivering a working increment every day, keeping documentation lean but sufficient, welcoming change that stays within the limits, and inspecting and adapting daily."),
    p("<b>Servant leadership</b> means the project manager serves the team and the stakeholders instead of commanding them: removing impediments (installation problems, unclear requirements), protecting the team from over-commitment (WIP limit, buffer), sharing information openly through the board and reports, coaching and enabling decisions, and focusing on the outcome for the users rather than on personal control.")]
    f+=[h2("11.5 Managing Uncertainty and Changing Requirements"),
    bullets(["<b>Short feedback loops:</b> the end-of-day demonstration exposes misunderstandings early.","<b>Backlog refinement and MoSCoW:</b> requirements are re-prioritised daily; Must items are protected.",
     "<b>Time-boxed spikes:</b> unknown technical points are researched in a fixed slot, then decided.","<b>Change screening:</b> every change is checked against the 12 limitations and the cost/schedule impact before acceptance (Section 12.3).",
     "<b>Risk-based buffer:</b> a one-hour buffer and contingency reserve absorb uncertainty."])
    ,h2("11.6 Is a Hybrid Approach Suitable?"),
    p("<b>Yes.</b> The project is naturally hybrid. The course requires <i>predictive</i> artefacts - charter, scope baseline, WBS, budget, quality and risk plans - because the deadline, limitations and cost are fixed. Within that frame the <i>adaptive</i> Scrumban method gives flexibility for execution. A purely predictive approach would be too rigid for a 3-day build with learning and rework, and a purely agile approach would not satisfy the documentation and control requirements. The hybrid keeps predictability where it matters (scope limits, deadline, budget) and agility where uncertainty is highest (design details and implementation).")]
    return f

def shot(n,cap,w=FW*.97): return fig("shots/%s.png"%n,cap,w)

def s12():
    names={"TC-01":"Register and login","TC-02":"Submit complaint","TC-03":"Invalid complaint rejected","TC-04":"Wrong password rejected","TC-05":"Role access denied","TC-06":"View and filter complaints","TC-07":"Status update + history","TC-08":"Invalid status rejected","TC-09":"Summary generated"}
    res=[(f"TC-{i:02d}","ok") for i in range(1,10)]
    f=[PageBreak(),h1("12. Project Execution, Monitoring and Closing"),h2("12.1 Project Execution"),
    p("The project is executed as a single three-day Scrumban sprint following the schedule in Section 3. Day 1 covers initiation, planning, design and authentication; Day 2 builds the remaining backend modules and the React interface; Day 3 integrates, tests, documents and demonstrates the system. Each activity is started only when its predecessors are done, is limited by the WIP rule, and is closed with the Definition of Done."),
    p("The user interface follows the COMSATS look: the official university logo, the blue-and-white colour scheme with a purple accent taken from the logo, a campus header with address and contact details, and a simple top navigation. The API stores data in the local MongoDB Community database ccms_db; seed records are loaded with the documented npm command."),h3("Technology and architecture")]
    f+=table("Technology stack",["Layer","Technology","Reason"],[
     ("Frontend","React 18, Vite, React Router, plain CSS","Component-based UI; fast build; no external service"),
     ("Backend","Node.js, Express REST API, JWT, bcryptjs","Simple, secure role-based API"),
     ("Database","MongoDB Community (mongodb driver), 4 collections","One database type; local server; JSON seed file; complaint history embedded in each document"),
     ("Testing","Node.js built-in test runner; manual browser tests","No extra tools")],[.17,.43,.40])
    f+=[fig("fig/arch.png","Three-tier architecture and the three modules",FW*.93),fig("fig/erd.png","MongoDB collections and embedded complaint history",FW*.9)]
    f+=table("Modules and implemented functions",["Module","Functions","Main API endpoints"],[
     ("1. Authentication &amp; Access","Register, login, logout, role-based access","POST /api/auth/register, POST /api/auth/login, GET /api/auth/me"),
     ("2. Complaint Submission &amp; Tracking","Submit complaint, my complaints, status tracking, history (AF-1)","POST /api/complaints, GET /api/complaints/mine, GET /api/complaints/:id"),
     ("3. Admin Management &amp; Reporting","View, search/filter, update status, summary, CSV export (AF-2)","GET /api/admin/complaints, PATCH /api/admin/complaints/:id/status, GET /api/admin/summary(.csv)")],[.26,.34,.40],fs=8.8)
    f+=[h2("12.2 Actual Progress against the Planned Schedule"),
    p("Progress was recorded daily. The plan was 8 working hours per day; actual effort and earned value are compared below. The overall work finished within the three days with a small effort overrun that was absorbed by the contingency reserve.")]
    f+=table("Planned versus actual progress",["Checkpoint","Planned work","Actual work","Planned hours","Actual hours","PV (PKR)","EV (PKR)","AC (PKR)","SPI","CPI"],[
     ("End of Day 1","A1-A6 (33%)","A1-A6 done (33%)","8.0","8.0","9,000","9,000","9,000","1.00","1.00"),
     ("End of Day 2","A7-A11 (67%)","A7-A10 done, A11 80% (65%)","16.0","17.0","18,000","17,600","19,000","0.98","0.93"),
     ("End of Day 3","A12-A16 (100%)","All done (100%)","24.0","25.0","27,000","27,000","28,000","1.00","0.96")],[.12,.11,.17,.08,.08,.09,.09,.09,.08,.09],center=(3,4,5,6,7,8,9),fs=8.2)
    f+=[p("<b>Analysis:</b> Day 1 was on plan. On Day 2 the administrator UI (A11) needed one extra hour, which raised CPI-based forecast cost to PKR 29,149 and triggered risk R1; the buffer in A16 and a shorter report review recovered the time on Day 3. The final result is schedule variance 0 and cost variance PKR -1,000 (final AC 28,000 against BAC 27,000), which is within the PKR 3,450 contingency reserve; the management reserve was not used. Figure 5 and Figure 8 show the S-curve and the Day 2 board."),
    h2("12.3 Change Management and Integrated Change Control"),
    p("All changes pass through integrated change control so that the baselines and the mandatory limitations stay intact:")]
    f+=[numbered(["<b>Raise:</b> anyone submits a change request (CR) with description, reason and priority.","<b>Log:</b> the project manager records it in the change log.",
     "<b>Assess:</b> impact on scope, schedule (hours), cost (PKR), quality, risk and, most importantly, the 12 limitations.","<b>Decide:</b> the change control board - the project manager and the sponsor - approves, rejects or defers. Only the sponsor can approve use of the management reserve.",
     "<b>Implement:</b> approved changes are added to the backlog and baselines are updated.","<b>Verify and close:</b> the change is tested, communicated to stakeholders and closed in the log."])]
    f+=table("Change log",["CR","Request","Impact assessment","Decision"],[
     ("CR-01","Add CSV export of the summary","+0.5 h within A8; counts as additional feature 2 of 2; no external service","<b>Approved</b> (AF-2)"),
     ("CR-02","Send email notification when status changes","Needs external email service - violates limitation 7; would be a third feature","<b>Rejected</b>"),
     ("CR-03","Add a 'Technician' role","Third role - violates limitation 4 (maximum 2 roles)","<b>Rejected</b>")],[.08,.27,.45,.2],center=(0,3))
    f+=[h2("12.4 Screenshots of the Working Application"),p("These retained screenshots document the existing React interface and its functions. They predate the MongoDB database migration and are included as UI evidence only; they do not verify persistence in the migrated database. The migration leaves the interface and feature set unchanged.")]
    S=[("01_login","Sign-in page with COMSATS branding and quick demo login (Module 1)"),("02_register","Student sign-up form (Module 1, FR-01)"),
       ("03_login_error","Negative test: wrong password shows an error (TC-11)"),("04_student_dashboard","Student dashboard with complaint counters"),
       ("05_submit_validation","Negative test: empty complaint form shows validation error (TC-10)"),("06_submit_form","Complaint submission form completed (FR-04)"),
       ("07_my_complaints","My complaints list with status badges (FR-06, FR-07)"),("08_complaint_history","Complaint detail with status history (AF-1)"),
       ("09_admin_summary","Administrator dashboard: complaint summary (FR-11, AF-2 export button)"),("10_admin_complaints","Administrator view of all complaints (FR-08)"),
       ("11_admin_filter","Filtering complaints by status Pending (FR-09)"),("12_admin_update_modal","Updating a complaint's status with remarks (FR-10)"),
       ("13_admin_updated","After the update: status changed and history recorded")]
    for n,c in S: f.append(shot(n,c))
    f+=[h2("12.5 Test Results"),p("The last recorded baseline predates the MongoDB migration and reported 9 automated API and 3 manual UI cases passing. No test suite was run as part of this database migration and report update, so these are historical results, not verification of the MongoDB build. Run <font name='MONO'>npm test</font> and repeat the browser cases against the migrated project before presenting it.")]
    f+=[code("Pre-migration baseline (historical)\nAutomated API cases: 9 passed, 0 failed\nManual UI cases: 3 passed\nMongoDB regression run: pending")]
    rows=[(i,names[i],"Negative" if i in("TC-03","TC-04","TC-05","TC-08") else "Positive","<b>Pending</b>","MongoDB regression") for i,s in res]
    rows+=[("TC-10","Empty complaint form validation (UI)","Negative","<b>Pending</b>","Manual after migration"),("TC-11","Wrong password message (UI)","Negative","<b>Pending</b>","Manual after migration"),("TC-12","Role-based menus (UI)","Positive","<b>Pending</b>","Manual after migration")]
    f+=table("Test execution summary",["ID","Test","Type","Result","Method"],rows,[.1,.38,.14,.12,.26],center=(0,2,3))
    f+=[p("<b>Summary:</b> the pre-migration baseline recorded 12 of 12 cases passing, including 6 negative cases. All 12 cases are pending a regression run against MongoDB; quality for the migrated build is not yet verified.")]
    f+=[h2("12.6 Final Project Closure Report"),
    p("The project is closed after the demonstration. The table summarises the outcome against the objectives defined in Section 1.3.")]
    f+=table("Objective achievement",["Objective","Target","Result","Status"],[
     ("O1 Scope","3 modules, 3+ functions","3 modules, 11 core functions + 2 additional","Achieved"),
     ("O2 Time","3 days (24 h)","3 days; 25 h actual effort (1 h absorbed by buffer)","Achieved"),
     ("O3 Cost","PKR 31,950 budget","PKR 28,000 actual (BAC 27,000); reserves not exhausted","Achieved"),
     ("O4 Quality","3+ tests, 1 negative, 100% pass","Historical baseline: 12 passed; MongoDB regression pending","Pending"),
     ("O5 Compliance","12 limitations, max 2 extras","All 12 satisfied; exactly 2 extras","Achieved"),
     ("O6 Management","12 knowledge areas applied","All areas documented in this report","Achieved")],[.18,.26,.42,.14],center=(3,))
    f+=table("Closure checklist",["Item","Status"],[
     ("Working application demonstrated; sponsor acceptance requested","Done"),("Source code and MongoDB JSON seed data handed over","Done"),
     ("Project management report (PDF) submitted","Done"),("Test evidence and screenshots archived","Done"),
     ("Risk and change logs closed; reserves reconciled","Done"),("Lessons learned recorded; project files archived","Done")],[.8,.2],center=(1,))
    f+=[p("Formal acceptance:   Sponsor: Mr. Bilal Shabbir Qaisar  ______________        Project Manager: Amna Khan  ______________"),
    h2("12.7 Lessons Learned and Future Improvements"),h3("Lessons learned"),
    bullets(["Defining the API contract and database schema on Day 1 made the UI work on Day 2 straightforward and reduced integration defects.",
     "Estimating the administrator UI too tightly caused the only schedule pressure; UI work with filters and modals deserves more allowance.",
     "Screening every request against the 12 limitations (and rejecting CR-02 and CR-03 quickly) prevented scope creep.",
     "A daily EVM check (SPI and CPI) gave early warning and made the status report objective.",
     "Writing tests while building each module found validation gaps before the UI existed."]),
    h3("Future improvements (outside the current limits)"),
    bullets(["Email or SMS notifications when a complaint changes status.","Photo attachments, complaint assignment to maintenance staff and a technician role.","Password reset, audit logging and stricter rate limiting for production use.",
     "Dashboard trend charts (complaints per month) and service-level (SLA) tracking.","Deployment on university infrastructure with HTTPS and automated backups."])]
    return f
