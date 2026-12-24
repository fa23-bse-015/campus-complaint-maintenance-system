const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs');
const bcrypt = require('bcryptjs');
const db = require('./db');
const { sign, requireAuth, requireRole } = require('./auth');

const STATUSES = ['Pending', 'In Progress', 'Resolved', 'Rejected'];
const PRIORITIES = ['Low', 'Medium', 'High'];
const app = express();
app.use(cors());
app.use(express.json());

const users = () => db.collection('users');
const categories = () => db.collection('categories');
const complaints = () => db.collection('complaints');
const bad = (res, msg, code = 400) => res.status(code).json({ error: msg });
const str = (v) => (typeof v === 'string' ? v.trim() : '');
const wrap = (fn) => (req, res, next) => Promise.resolve(fn(req, res, next)).catch(next);
const numericId = (value) => {
  const id = Number(value);
  return Number.isSafeInteger(id) && id > 0 ? id : null;
};
const publicDocument = (doc) => {
  if (!doc) return null;
  const { _id, ...fields } = doc;
  return { ...fields, id: _id };
};
const dateString = (value) => value instanceof Date
  ? value.toISOString().slice(0, 19).replace('T', ' ')
  : value;
const escapeRegex = (value) => value.replace(/[.*+?^\x24{}()|[\]\\]/g, '\\$&');

async function complaintView(doc, includeHistory = false) {
  if (!doc) return null;
  const [category, student] = await Promise.all([
    categories().findOne({ _id: doc.category_id }, { projection: { name: 1 } }),
    users().findOne({ _id: doc.student_id }, { projection: { full_name: 1, reg_no: 1 } }),
  ]);
  const { _id, history = [], ...fields } = doc;
  const view = {
    ...fields,
    id: _id,
    category: category?.name || null,
    student_name: student?.full_name || null,
    student_reg_no: student?.reg_no || null,
    created_at: dateString(fields.created_at),
    updated_at: dateString(fields.updated_at),
  };

  if (includeHistory) {
    const actorIds = [...new Set(history.map((entry) => entry.changed_by).filter(Number.isSafeInteger))];
    const actors = actorIds.length
      ? await users().find({ _id: { $in: actorIds } }, { projection: { full_name: 1 } }).toArray()
      : [];
    const names = new Map(actors.map((actor) => [actor._id, actor.full_name]));
    view.history = history.map((entry) => ({
      ...entry,
      changed_at: dateString(entry.changed_at),
      changed_by_name: names.get(entry.changed_by) || null,
    }));
  }
  return view;
}

/* ============ MODULE 1: Authentication & User Access ============ */
app.post('/api/auth/register', wrap(async (req, res) => {
  const full_name = str(req.body.full_name), reg_no = str(req.body.reg_no);
  const email = str(req.body.email).toLowerCase(), password = req.body.password || '';
  if (full_name.length < 3) return bad(res, 'Full name must be at least 3 characters');
  if (!reg_no) return bad(res, 'Registration number is required');
  if (!/^\S+@\S+\.\S+$/.test(email)) return bad(res, 'A valid email address is required');
  if (password.length < 6) return bad(res, 'Password must be at least 6 characters');
  if (await users().findOne({ email }, { projection: { _id: 1 } })) return bad(res, 'Email is already registered', 409);

  const user = {
    _id: await db.nextId('users'),
    full_name,
    reg_no,
    email,
    password_hash: bcrypt.hashSync(password, 10),
    role: 'student',
    created_at: new Date(),
  };
  try {
    await users().insertOne(user);
  } catch (error) {
    if (error.code === 11000) return bad(res, 'Email is already registered', 409);
    throw error;
  }
  const sessionUser = { id: user._id, full_name, reg_no, email, role: 'student' };
  res.status(201).json({ token: sign(sessionUser), user: sessionUser });
}));

app.post('/api/auth/login', wrap(async (req, res) => {
  const row = await users().findOne({ email: str(req.body.email).toLowerCase() });
  if (!row || !bcrypt.compareSync(req.body.password || '', row.password_hash)) return bad(res, 'Invalid email or password', 401);
  const user = { id: row._id, full_name: row.full_name, reg_no: row.reg_no, email: row.email, role: row.role };
  res.json({ token: sign(user), user });
}));

app.get('/api/auth/me', requireAuth, wrap(async (req, res) => {
  const user = await users().findOne(
    { _id: numericId(req.user.id) },
    { projection: { full_name: 1, reg_no: 1, email: 1, role: 1 } },
  );
  user ? res.json(publicDocument(user)) : bad(res, 'User not found', 404);
}));

app.get('/api/categories', requireAuth, wrap(async (_req, res) => {
  const rows = await categories().find({}).sort({ _id: 1 }).toArray();
  res.json(rows.map(publicDocument));
}));

/* ============ MODULE 2: Complaint Submission & Tracking (Student) ============ */
app.post('/api/complaints', requireAuth, requireRole('student'), wrap(async (req, res) => {
  const title = str(req.body.title), description = str(req.body.description), location = str(req.body.location);
  const category_id = Number(req.body.category_id), priority = req.body.priority || 'Medium';
  if (title.length < 5) return bad(res, 'Title must be at least 5 characters');
  if (description.length < 10) return bad(res, 'Description must be at least 10 characters');
  if (!location) return bad(res, 'Location is required');
  if (!PRIORITIES.includes(priority)) return bad(res, 'Invalid priority');
  if (!(await categories().findOne({ _id: category_id }, { projection: { _id: 1 } }))) {
    return bad(res, 'Please select a valid category');
  }

  const id = await db.nextId('complaints');
  const now = new Date();
  const complaint = {
    _id: id,
    student_id: numericId(req.user.id),
    category_id,
    title,
    description,
    location,
    priority,
    status: 'Pending',
    created_at: now,
    updated_at: now,
    history: [{
      id: await db.nextId('status_history'),
      complaint_id: id,
      old_status: null,
      new_status: 'Pending',
      remarks: 'Complaint submitted',
      changed_by: numericId(req.user.id),
      changed_at: now,
    }],
  };
  await complaints().insertOne(complaint);
  res.status(201).json(await complaintView(complaint));
}));

app.get('/api/complaints/mine', requireAuth, requireRole('student'), wrap(async (req, res) => {
  const rows = await complaints().find({ student_id: numericId(req.user.id) }).sort({ _id: -1 }).toArray();
  res.json(await Promise.all(rows.map((row) => complaintView(row))));
}));

app.get('/api/complaints/:id', requireAuth, wrap(async (req, res) => {
  const id = numericId(req.params.id);
  const complaint = id ? await complaints().findOne({ _id: id }) : null;
  if (!complaint) return bad(res, 'Complaint not found', 404);
  if (req.user.role !== 'admin' && complaint.student_id !== numericId(req.user.id)) return bad(res, 'Access denied', 403);
  res.json(await complaintView(complaint, true));
}));

/* ============ MODULE 3: Administration & Reporting (Admin) ============ */
app.get('/api/admin/complaints', requireAuth, requireRole('admin'), wrap(async (req, res) => {
  const conditions = [];
  const { status, category_id, priority, q } = req.query;
  if (status) conditions.push({ status });
  if (category_id) conditions.push({ category_id: Number(category_id) });
  if (priority) conditions.push({ priority });
  if (q) {
    const pattern = escapeRegex(str(q));
    const matchingUsers = await users().find(
      { full_name: { $regex: pattern, $options: 'i' } },
      { projection: { _id: 1 } },
    ).toArray();
    const search = [
      { title: { $regex: pattern, $options: 'i' } },
      { location: { $regex: pattern, $options: 'i' } },
    ];
    if (matchingUsers.length) search.push({ student_id: { $in: matchingUsers.map((user) => user._id) } });
    conditions.push({ $or: search });
  }
  const filter = conditions.length === 0 ? {} : conditions.length === 1 ? conditions[0] : { $and: conditions };
  const rows = await complaints().find(filter).sort({ _id: -1 }).toArray();
  res.json(await Promise.all(rows.map((row) => complaintView(row))));
}));

app.patch('/api/admin/complaints/:id/status', requireAuth, requireRole('admin'), wrap(async (req, res) => {
  const status = req.body.status, remarks = str(req.body.remarks);
  if (!STATUSES.includes(status)) return bad(res, 'Invalid status value');
  const id = numericId(req.params.id);
  const current = id ? await complaints().findOne({ _id: id }) : null;
  if (!current) return bad(res, 'Complaint not found', 404);
  if (current.status === status) return bad(res, 'Complaint is already "' + status + '"');

  const now = new Date();
  const updated = await complaints().findOneAndUpdate(
    { _id: id, status: current.status },
    {
      $set: { status, updated_at: now },
      $push: {
        history: {
          id: await db.nextId('status_history'),
          complaint_id: id,
          old_status: current.status,
          new_status: status,
          remarks: remarks || null,
          changed_by: numericId(req.user.id),
          changed_at: now,
        },
      },
    },
    { returnDocument: 'after', includeResultMetadata: false },
  );
  if (!updated) return bad(res, 'Complaint changed; reload and try again', 409);
  res.json(await complaintView(updated));
}));

async function buildSummary() {
  const total = await complaints().countDocuments();
  const [statusRows, priorityRows, categoryRows, categoriesList] = await Promise.all([
    complaints().aggregate([{ $group: { _id: '$status', count: { $sum: 1 } } }]).toArray(),
    complaints().aggregate([{ $group: { _id: '$priority', count: { $sum: 1 } } }]).toArray(),
    complaints().aggregate([{ $group: { _id: '$category_id', count: { $sum: 1 } } }]).toArray(),
    categories().find({}).sort({ _id: 1 }).toArray(),
  ]);
  const fill = (keys, rows) => keys.map((key) => ({
    label: key,
    count: Number((rows.find((row) => row.label === key) || {}).count || 0),
  }));
  const byStatus = fill(STATUSES, statusRows.map((row) => ({ label: row._id, count: row.count })));
  const byPriority = fill(PRIORITIES, priorityRows.map((row) => ({ label: row._id, count: row.count })));
  const categoryCounts = new Map(categoryRows.map((row) => [row._id, Number(row.count)]));
  const byCategory = categoriesList.map((category) => ({
    label: category.name,
    count: categoryCounts.get(category._id) || 0,
  }));
  const resolved = byStatus.find((row) => row.label === 'Resolved').count;
  return {
    total,
    byStatus,
    byPriority,
    byCategory,
    resolutionRate: total ? Math.round((resolved / total) * 100) : 0,
    generatedAt: new Date().toISOString(),
  };
}

app.get('/api/admin/summary', requireAuth, requireRole('admin'), wrap(async (_req, res) =>
  res.json(await buildSummary())));

// Additional feature #2: CSV export of the complaint summary
app.get('/api/admin/summary.csv', requireAuth, requireRole('admin'), wrap(async (_req, res) => {
  const summary = await buildSummary();
  const lines = [
    'Section,Label,Count',
    'Overall,Total Complaints,' + summary.total,
    'Overall,Resolution Rate %,' + summary.resolutionRate,
  ];
  [['Status', summary.byStatus], ['Category', summary.byCategory], ['Priority', summary.byPriority]]
    .forEach(([section, rows]) => rows.forEach((row) => lines.push(section + ',' + row.label + ',' + row.count)));
  res.type('text/csv').attachment('complaint-summary.csv').send(lines.join('\n'));
}));

/* ============ Serve the built React client ============ */
const pub = path.join(__dirname, '..', 'public');
if (fs.existsSync(pub)) {
  app.use(express.static(pub));
  app.get(/^\/(?!api).*/, (_req, res) => res.sendFile(path.join(pub, 'index.html')));
}
app.use((err, _req, res, _next) => {
  console.error(err);
  res.status(500).json({ error: 'Server error - check whether the local MongoDB service is running.' });
});

module.exports = app;
