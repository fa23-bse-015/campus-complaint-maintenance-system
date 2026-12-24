# Campus Complaint & Maintenance Management System (CCMS)
CSE-494 Software Project Management - Final-term Fall-2026 - Amna Khan (FA23-BSE-015)
Stack: React 18 (Vite) + Node.js/Express + MongoDB Community Server (local). No AI, external API, or cloud service.

## 1. Start the database
Make sure the local MongoDB Server service is running at 127.0.0.1:27017. The app creates the database ccms_db and its collections automatically on first start. Complaint status history is embedded in each complaint document; an internal counter collection preserves the existing numeric IDs.

The converted demo snapshot is in database/ccms_seed.json. Run npm run seed to import the sample users, complaints, and status history.

## 2. Run the application (Node.js 20.19+ required)
From the app folder:

    npm run setup     # first time only
    npm run build     # first time, or after client changes
    npm run seed      # optional demo users and complaints
    npm start         # open http://localhost:5000

Demo logins: Student `student@cui.edu.pk` / `Student@123` - Administrator `admin@cui.edu.pk` / `Admin@123`

The default MongoDB connection is `mongodb://127.0.0.1:27017` and the database name is `ccms_db`. If your local server uses a different connection string or database name, set `MONGODB_URI` and optionally `DB_NAME` before `npm start`.

PowerShell example:

    $env:MONGODB_URI = "mongodb://127.0.0.1:27017"
    $env:DB_NAME = "ccms_db"
    npm start

Development mode: `npm run dev:server` (port 5000) and `npm run dev:client` (port 5173).
Tests: `npm test` (9 API tests; uses the separate MongoDB database `ccms_test`).

## Folders
`app/` source code (client and server) | `database/ccms_seed.json` converted MongoDB seed snapshot | `screenshots/` | `CCMS_Project_Management_Report.pdf` | `report-source/` Python source for the report
