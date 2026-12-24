from rl import *
from pm_data import *

def clock(t,end=False):
    h=t%8; d=int(t//8)
    if end and h==0: d-=1; h=8
    w=9+h if (h<4 or (end and h==4)) else 10+h
    return "%02d:%02d"%(int(w),int(round((w%1)*60)))

def cover():
    f=[sp(128),p("<font size=24 color='#4B1F7A'><b>Project Management Plan &amp; Report</b></font>",ParagraphStyle("c",alignment=TA_CENTER,leading=30)),
       sp(6),p("<font size=17 color='#6B3FA0'><b>Campus Complaint and Maintenance Management System</b></font>",ParagraphStyle("c",alignment=TA_CENTER,leading=24)),
       sp(6),p("<font size=11.5 color='#5E5470'>Final-term Examination Fall-2026  |  CLO-5  |  Question 1 (50 Marks)</font>",ParagraphStyle("c",alignment=TA_CENTER)),sp(18)]
    rows=[("Student Name","Amna Khan"),("Registration No.","CUI/FA23-BSE-015/SWL"),("Program / Semester","BS Software Engineering (BSE) / 7th Semester"),
          ("Batch / Section","FA23 / Section A"),("Course Title","Software Project Management"),("Course Code / Credit Hours","CSE-494 / 3(2,1)"),
          ("Course Instructor","Mr. Bilal Shabbir Qaisar"),("Maximum Marks","50"),("Submission","Complete Project Management Report (PDF) with working software, source code and database export")]
    t=Table([[Paragraph("<b>%s</b>"%a,ParagraphStyle("k",fontName="TNR",fontSize=11,leading=14)),Paragraph(b,ParagraphStyle("v",fontName="TNR",fontSize=11,leading=14))] for a,b in rows],colWidths=[FW*.34,FW*.66])
    t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.6,colors.HexColor("#B9A6D3")),("BACKGROUND",(0,0),(0,-1),LAV2),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),6),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    return f+[t,NextPageTemplate("main"),PageBreak()]

def toc():
    t=TableOfContents(); t.levelStyles=tocs; t.dotsMinLevel=0
    return [Paragraph("Table of Contents",ParagraphStyle("tt",parent=h1s)),sp(4),t,PageBreak()]

def s1():
    f=[h1("1. Project Introduction and Initiation")]
    f+=[h2("1.1 Project Introduction and Background"),
    p("Universities depend on well-maintained classrooms, laboratories, furniture, electrical supply and internet connectivity. At COMSATS University Islamabad, Sahiwal Campus, students currently report faults verbally or through informal messages. Reports are easily lost, there is no record of who reported what, and students cannot see whether anyone has acted on their complaint."),
    p("The <b>Campus Complaint and Maintenance Management System (CCMS)</b> is a small web application that lets students submit facility complaints and track them, and lets an administrator view complaints, update their status and generate a simple complaint summary. The system is delivered as a Software Project Manager and development-team exercise under a strict deadline of <b>exactly three days</b> and under the mandatory limitations of the Final-term paper (Section 2.7)."),
    h2("1.2 Problem Statement"),
    p("There is no single, reliable channel through which students can report campus facility problems and follow their resolution. As a result, complaints are duplicated or forgotten, the maintenance office has no consolidated view of open problems, and management cannot measure how many complaints are received or resolved. A simple, role-based complaint system is needed that can be designed, built, tested and demonstrated within three days, without AI, external APIs or cloud services."),
    h2("1.3 Project Objectives"),
    bullets(["<b>O1 (Scope):</b> Deliver three functional modules (Authentication &amp; Access, Complaint Submission &amp; Tracking, Admin Management &amp; Reporting) with at least three working functionalities (11 core functions are delivered).",
             "<b>O2 (Time):</b> Complete planning, development, testing, documentation and demonstration within exactly 3 days (24 working hours).",
             "<b>O3 (Cost):</b> Complete the work within the approved budget of PKR 31,950 (cost baseline PKR 30,450 plus management reserve).",
             "<b>O4 (Quality):</b> Execute at least 3 test cases including a negative test case (12 are planned) and achieve a 100% pass rate before the demonstration.",
             "<b>O5 (Compliance):</b> Respect all 12 mandatory project limitations, with no more than 2 additional features.",
             "<b>O6 (Management):</b> Apply the Software Project Management knowledge areas covered in CSE-494 and maintain a progress record as development evidence."]),
    h2("1.4 Project Justification"),
    bullets(["<b>Business need:</b> a transparent channel for facility complaints and a status record for every complaint.",
             "<b>Benefits:</b> faster response by the maintenance office, fewer lost or duplicated complaints, measurable service levels (complaint counts and resolution rate).",
             "<b>Feasibility:</b> technically feasible (standard open-source web stack), economically feasible (PKR 31,950 including reserves, no licence fees), operationally feasible (simple two-role workflow) and schedule feasible (24 working hours).",
             "<b>Academic value:</b> a complete, realistic case that demonstrates all twelve areas of the Software Project Management syllabus (CLO-5)."]),
    h2("1.5 Project Manager's Responsibilities"),
    bullets(["Initiate the project, prepare the charter and obtain sponsor (instructor) approval of the topic and scope.",
             "Define and control the scope, schedule, cost, quality and risks and maintain the baselines.",
             "Plan and track the three-day sprint, run the daily review and keep the project progress record and evidence.",
             "Manage stakeholders and communications, including progress reports to the instructor.",
             "Decide on resources and procurement (none required) and manage the team and its workload.",
             "Lead integrated change control so that every change respects the mandatory limitations.",
             "Ensure the working application, source code, database export and report are delivered and demonstrated, and complete project closure."]),
    h2("1.6 Project Charter")]
    f+=kv("Project charter of CCMS",[("Project title","Campus Complaint and Maintenance Management System (CCMS)"),
     ("Project sponsor","Mr. Bilal Shabbir Qaisar, Course Instructor, CSE-494 (approves scope and evaluates deliverables)"),
     ("Project manager","Amna Khan (FA23-BSE-015) - authority over day-to-day decisions, task assignment and use of contingency reserve"),
     ("Purpose","To let students submit and track facility complaints and let the administrator manage and summarise them."),
     ("Measurable objectives","3 modules, 3+ functionalities, 3-day delivery, budget PKR 31,950, 3+ test cases (12 planned) with a negative case, 100% pass rate."),
     ("High-level requirements","Student registration/login; complaint submission; complaint tracking; admin view, filter and status update; complaint summary."),
     ("Key deliverables","Working React/Node.js application, source code, MongoDB JSON seed data, project management report (PDF), demonstration."),
     ("Summary schedule","Day 1: initiation, planning, design, authentication backend. Day 2: remaining backend and React UI. Day 3: integration, testing, report, demonstration."),
     ("Summary budget","Activity cost PKR 27,000 + contingency PKR 3,450 = cost baseline PKR 30,450; management reserve PKR 1,500; total PKR 31,950."),
     ("Constraints","Exactly 3 days; max 3 modules, 2 roles, 5 tables; one database type; no AI/ML/automation tools, payment gateway, external APIs or cloud services; max 2 additional features."),
     ("Assumptions","Laptop, Node.js and open-source libraries are available; instructor approves the proposed scope; the project is built and demonstrated by the student."),
     ("Major risks","Effort under-estimation, integration defects, scope creep, hardware failure (Section 6)."),
     ("Approval","Project Manager: Amna Khan  ______________      Sponsor: Mr. Bilal Shabbir Qaisar  ______________")])
    f+=[h2("1.7 Organizational Structure and Project Environment"),
    p("CCMS runs inside the Department of Computer Sciences as a <b>weak-matrix, project-based</b> arrangement: the project manager coordinates the work but the instructor (sponsor) holds final authority on scope and acceptance. The project team is small, so one person fills several roles, as shown in Figure 1."),
    fig("fig/org.png","Organizational structure of the CCMS project",FW*.85),
    h3("Enterprise environmental factors"),
    bullets(["Academic calendar and strict 3-day examination window; mandatory limitations set by the course instructor.","Available infrastructure: personal laptop, campus internet and electricity; open-source tooling only.","University policies on academic integrity: the student must develop and demonstrate the work personally."]),
    h3("Organizational process assets"),
    bullets(["Course templates and lecture material on the Project Management Body of Knowledge knowledge areas.","Previous course deliverables and lessons learned (mid-term project) used as references for report structure and estimation."]),
    h2("1.8 Project Team Composition and Responsibilities")]
    f+=table("Project team composition",["Role","Assigned to","Responsibilities"],[
      ("Project Manager","Amna Khan","Planning, scope/schedule/cost/risk control, reporting, stakeholder communication, closure"),
      ("Business Analyst / Scrum Master","Amna Khan","Requirements, backlog, daily review, impediment removal, Kanban board"),
      ("System Designer / Developer","Amna Khan","Data model, API and UI design; React, Express and MongoDB implementation"),
      ("QA Tester","Amna Khan","Test cases, test execution, defect logging and verification"),
      ("Documentation Lead","Amna Khan","Project management report, screenshots, database export, demo script"),
      ("Sponsor / Evaluator","Mr. Bilal Shabbir Qaisar","Approves scope, reviews progress, evaluates deliverables")],[.24,.2,.56],bold0=True)
    f+=[p("<i>Note:</i> the project is developed by a single student team member who wears each of the above hats; responsibilities are separated by role so that the RACI matrix (Section 7) stays valid if the team is enlarged.")]
    return f

def s2():
    f=[PageBreak(),h1("2. Project Scope Management"),h2("2.1 Project Scope Statement"),
    p("<b>Product scope:</b> a web application with two user roles. A <b>Student</b> can register, sign in, submit complaints about classrooms, laboratories, furniture, electricity or internet connectivity, view his or her complaints and track their status. An <b>Administrator</b> can sign in, view all complaints, search and filter them, update a complaint's status with remarks and generate a complaint summary. The application is organised into exactly three modules and stores its data in one local MongoDB database with four collections: users, categories, complaints (including embedded status history) and internal ID counters."),
    p("<b>Project scope:</b> all work needed to plan, design, build, test, document and demonstrate the application within three days, delivered as: working software, source code, database export, project management report and a live demonstration."),
    h2("2.2 Functional and Non-Functional Requirements")]
    f+=table("Functional requirements",["ID","Requirement","Module","Priority"],[
     ("FR-01","A visitor can register as a student with name, registration number, email and password","1","Must"),
     ("FR-02","Students and the administrator can sign in and sign out securely","1","Must"),
     ("FR-03","Access is restricted by role (Student / Administrator)","1","Must"),
     ("FR-04","A student can submit a complaint with category, title, location, description and priority","2","Must"),
     ("FR-05","All inputs are validated and meaningful error messages are displayed","2","Must"),
     ("FR-06","A student can list his or her own complaints","2","Must"),
     ("FR-07","A student can track the status of each complaint (Pending, In Progress, Resolved, Rejected)","2","Must"),
     ("FR-08","The administrator can view all complaints","3","Must"),
     ("FR-09","The administrator can search and filter complaints by text, status, category and priority","3","Must"),
     ("FR-10","The administrator can update a complaint's status with remarks","3","Must"),
     ("FR-11","The administrator can generate a complaint summary (totals by status, category and priority, resolution rate)","3","Must"),
     ("AF-1","<i>Additional feature 1:</i> status-history timeline for each complaint","2 / 3","Should"),
     ("AF-2","<i>Additional feature 2:</i> export of the complaint summary as a CSV file","3","Could")],[.09,.67,.1,.14],center=(0,2,3))
    f+=table("Non-functional requirements",["ID","Quality attribute","Requirement (measurable)"],[
     ("NFR-01","Usability","A student can submit a complaint in under 2 minutes with no training; every error message states what to correct"),
     ("NFR-02","Performance","Pages and API calls respond in under 500 ms for up to 1,000 complaints"),
     ("NFR-03","Security","Passwords stored as bcrypt hashes; JWT session tokens; role checks on every protected API; students see only their own complaints"),
     ("NFR-04","Reliability","Status and its history entry are atomically updated in one complaint document; data persists across restarts"),
     ("NFR-05","Portability","Runs on Windows with Node.js 20.19+ and a local MongoDB Community server; no cloud or external service needed"),
     ("NFR-06","Maintainability","Three clearly separated modules; consistent code structure; automated API tests"),
     ("NFR-07","Compatibility","Works in current Chrome, Edge and Firefox; responsive layout for small screens")],[.1,.18,.72],bold0=False,center=(0,))
    f+=[h2("2.3 In-Scope and Out-of-Scope Features")]
    f+=table("Scope boundaries",["In scope","Out of scope"],[
     ("Student registration and login; administrator login","Email, SMS or push notifications (would need external services)"),
     ("Complaint submission for five facility categories","File or photo attachments"),
     ("My-complaints list and status tracking","A third user role such as technician or HoD (limit: 2 roles)"),
     ("Admin list, search, filter and status update","Automatic complaint assignment or any AI/ML-based classification"),
     ("Complaint summary by status, category and priority","Payment gateway, external APIs, cloud hosting or third-party automation"),
     ("AF-1 status-history timeline; AF-2 CSV export","Password reset by email; multi-campus support; mobile application")],[.5,.5],zebra=True)
    f+=[h2("2.4 Work Breakdown Structure (WBS)"),
    p("The WBS decomposes the 100% of work into five level-2 work packages and 22 level-3 tasks. Every activity in the schedule (Section 3) maps to a WBS element."),
    fig("fig/wbs.png","Work Breakdown Structure of CCMS",FW*.97)]
    f+=table("WBS dictionary (work packages)",["WBS","Work package","Description / output","Activities"],[
     ("1.1","Project Management","Charter, plans, monitoring and control, PM report, closure","A1, A3, A15, A16"),
     ("1.2","Requirements &amp; Design","Requirements, scope statement, MongoDB data model with 4 collections, UI flow","A2, A4"),
     ("1.3","Development","Three backend modules, React UI, integration","A5-A12"),
     ("1.4","Testing &amp; Quality","12 test cases, execution, defect fixing, test report","A13"),
     ("1.5","Deliverables","Source code, database export, screenshots, demonstration","A14, A16")],[.08,.22,.50,.20],center=(0,))
    f+=[h2("2.5 Project Deliverables")]
    f+=table("Deliverables and acceptance criteria",["#","Deliverable","Acceptance criteria"],[
     ("D1","Working software application","All 11 core functions work end-to-end for both roles; demonstrated live"),
     ("D2","Source code","Complete React client and Node.js/Express server; runs with documented commands"),
     ("D3","Database seed data","MongoDB JSON seed file (database/ccms_seed.json) with demo data for the four collections"),
     ("D4","Project Management Report (PDF)","Covers all 12 required areas with the required items; professionally formatted"),
     ("D5","Test evidence","At least 3 test cases including a negative case; results recorded"),
     ("D6","Final demonstration","Student demonstrates the application and explains the work personally")],[.07,.33,.60],center=(0,))
    f+=[h2("2.6 Scope Validation and Scope Control"),
    p("<b>Scope validation</b> is the formal acceptance of completed deliverables. At the end of each day the project manager demonstrates the finished increment against the requirement list (FR-01 to FR-11) and the Definition of Done (code working, validated, tested, no open critical defects). The instructor performs the final validation during the demonstration against the acceptance criteria in Section 2.5."),
    p("<b>Scope control</b> prevents scope creep and keeps the project inside the mandatory limits: (1) the scope baseline consists of the scope statement, WBS and WBS dictionary; (2) every new idea is logged as a change request and checked against the 12 limitations before it is considered; (3) only two additional features are allowed, and both are already used (AF-1, AF-2), so further feature requests are rejected; (4) the number of modules, roles and tables is checked at each review; (5) the Must-have requirements are always built before the Should/Could items.")]
    f+=[h2("2.7 Limitations Imposed on the Project"),p("The following table identifies each mandatory limitation from the examination paper and shows how the project complies with it.")]
    f+=table("Compliance with mandatory project limitations",["#","Limitation","How CCMS complies","Status"],[
     ("1","Completed in exactly 3 days","24 working hours over 3 days of 8 hours; schedule in Section 3","Compliant"),
     ("2","Maximum 3 main functional modules","Exactly 3: Authentication &amp; Access; Complaint Submission &amp; Tracking; Admin Management &amp; Reporting","Compliant"),
     ("3","Only one type of database","MongoDB only (local MongoDB Community server)","Compliant"),
     ("4","Maximum 2 user roles","Student and Administrator","Compliant"),
     ("5","Maximum 5 database tables / data groups","4 MongoDB collections: users, categories, complaints, and internal counters; status history is embedded in complaint documents","Compliant"),
     ("6","No AI, ML, ChatGPT API or third-party automation tools","None used; classification and summaries use MongoDB aggregation","Compliant"),
     ("7","No payment gateway, external APIs or cloud services","Runs entirely on localhost; no outgoing network calls","Compliant"),
     ("8","At least 3 working functionalities","11 core functions (FR-01 to FR-11)","Compliant"),
     ("9","Student develops and demonstrates the application","Built, tested and demonstrated by the student","Compliant"),
     ("10","Maximum 2 additional features","AF-1 status history; AF-2 CSV export","Compliant"),
     ("11","Progress record and development evidence maintained","Kanban board, daily progress log, S-curve and screenshots (Section 12)","Compliant"),
     ("12","At least 3 test cases including one negative","12 test cases, 6 of them negative","Compliant")],[.05,.28,.52,.15],center=(0,3))
    return f

def s3():
    S=schedule(); names={a[0]:a for a in ACT}
    f=[PageBreak(),h1("3. Project Time Management"),h2("3.1 Project Activities"),
    p("Sixteen activities were identified by decomposing the WBS work packages. Each activity has a single owner role and an estimated effort in working hours.")]
    f+=table("Activity list",["ID","Activity","WBS","Role","Effort (h)"],[
     (a[0],a[1],w,a[4],"%g"%a[2]) for a,w in zip(ACT,["1.1.1","1.2.1","1.1.2","1.2.3","1.3","1.3.1","1.3.2","1.3.3","1.3.4","1.3.4","1.3.4","1.3.5","1.4","1.5","1.1.4","1.1.5"])]
     +[("","<b>Total</b>","","","<b>24</b>")],[.07,.46,.09,.24,.14],center=(0,2,4))
    f+=[h2("3.2 Activity Sequencing and Dependencies"),
    p("Activities are sequenced with the Precedence Diagramming Method using finish-to-start (FS) relationships. The logical critical path is A1-A2-A4-A5-A6-A8-A11-A12-A13-A14-A15-A16 with a length of 18.5 hours. Because one person performs all activities, the work is resource-levelled into a sequential 24-hour schedule; the non-critical activities (A3, A7, A9, A10) are performed in the gaps."),
    fig("fig/network.png","Activity network diagram (precedence diagram)",FW)]
    f+=table("Dependencies",["Activity","Predecessor(s)","Type","Reason"],[
     ("A2","A1","FS","Scope needs the approved charter"),("A3, A4","A2","FS","Plans and design need the requirements"),
     ("A5","A4","FS","Project setup follows the schema design"),("A6, A9","A5","FS","Both need the project skeleton"),
     ("A7, A8","A6","FS","Complaint and admin APIs need authentication"),("A10","A7, A9","FS","Student UI needs its API and layout"),
     ("A11","A8, A9","FS","Admin UI needs its API and layout"),("A12","A10, A11","FS","Integration needs both UIs"),
     ("A13, A14","A12 / A13","FS","Test the integrated system, then capture evidence"),("A15","A3, A14","FS","Report needs plans and test evidence"),
     ("A16","A15","FS","Final review needs the finished report")],[.14,.2,.1,.56],center=(0,1,2))
    f+=[h2("3.3 Estimate Activity Resources")]
    f+=table("Resource requirements",["Resource","Type","Used in","Quantity / availability"],[
     ("Project team (one student, several roles)","Human","A1-A16","24 working hours"),
     ("Laptop (8 GB RAM or more)","Equipment","A5-A16","1 (already owned)"),
     ("Node.js 20.19+, npm, VS Code, Git","Software (free)","A5-A14","Open source"),
     ("React, Vite, Express, mongodb, bcryptjs, jsonwebtoken","Libraries (free)","A5-A12","npm registry"),
     ("MongoDB Community Server","Software (free)","A4-A13","Local database server"),
     ("Web browser and PDF tools","Software (free)","A13-A15","Existing"),
     ("Electricity and internet","Utilities","All","3 days")],[.42,.16,.14,.28])
    f+=[h2("3.4 Estimate Activity Durations"),
    p("Durations were estimated with the three-point (PERT) technique, E = (O + 4M + P) / 6, using Optimistic = 0.75 M and Pessimistic = 1.5 M for each activity, and the PERT value was rounded to the nearest half hour to give the planned duration.")]
    rows=[]
    for a in ACT:
        M=a[2]; O=0.75*M; Pp=1.5*M; E=(O+4*M+Pp)/6; rows.append((a[0],"%.2f"%O,"%.2f"%M,"%.2f"%Pp,"%.2f"%E,"%g"%M))
    f+=table("Three-point duration estimates (hours)",["Activity","Optimistic (O)","Most likely (M)","Pessimistic (P)","PERT E","Planned"],rows,center=(0,1,2,3,4,5))
    f+=[h2("3.5 Gantt Chart"),fig("fig/gantt.png","Gantt chart of the 3-day schedule (8 working hours per day)",FW),
        h2("3.6 Three-Day Project Schedule"),
        p("Working hours are 09:00 to 18:00 with a one-hour break (13:00-14:00), giving 8 working hours per day.")]
    rows=[]
    for k,n,h,s,e,_,r in S:
        d=int(s//8)+1 if s<24 else 3; rows.append(("Day %d"%d,"%s - %s"%(clock(s),clock(e,True)),k+" "+n,"%g"%h))
    f+=table("Detailed 3-day schedule",["Day","Time","Activity","Hours"],rows,[.1,.18,.62,.1],center=(0,1,3))
    f+=table("Milestones",["Milestone","Target","Completion criteria"],[
     ("M1","End of Day 1","Charter, scope, WBS, design and Module 1 (authentication) complete"),
     ("M2","End of Day 2","Modules 2 and 3 and the React UI developed"),
     ("M3","End of Day 3","Testing finished, report complete, demonstration ready")],[.15,.2,.65],center=(0,1))
    f+=[h2("3.7 Controlling Schedule Delays"),
    bullets(["<b>Daily progress review:</b> actual hours and percent complete are compared with the plan at the end of every day and midday.",
     "<b>Schedule Performance Index (SPI):</b> SPI below 0.95 triggers corrective action; below 0.85 triggers scope trimming (Section 4.5).",
     "<b>Time-boxing and WIP limit:</b> each activity has a hard time-box; the Kanban board limits work in progress to two items.",
     "<b>Corrective actions in order:</b> (1) fast-track independent activities such as A9 with A7/A8; (2) cut Could-have work (AF-2) and then Should-have work (AF-1); (3) use contingency effort; (4) never reduce testing or break the mandatory limitations.",
     "<b>Buffer:</b> a one-hour buffer is protected inside A16 for unexpected issues before the demonstration.",
     "<b>Change control:</b> any request that affects the schedule follows integrated change control (Section 12.3)."])]
    return f
