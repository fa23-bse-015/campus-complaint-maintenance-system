// Automated API tests (Node built-in test runner). Run: npm test (needs local MongoDB; uses ccms_test)
process.env.DB_NAME = 'ccms_test'; // isolated MongoDB database so demo data is never touched
const { test, before, after } = require('node:test');
const assert = require('node:assert/strict');
const app = require('../src/app');
const db = require('../src/db');

let server, base, studentToken, adminToken, complaintId;
const call = async (method, url, body, token) => {
  const r = await fetch(base + url, { method, headers: { 'Content-Type': 'application/json', ...(token && { Authorization: `Bearer ${token}` }) }, body: body && JSON.stringify(body) });
  return { status: r.status, data: await r.json().catch(() => null) };
};
before(async () => { await db.init({ fresh: true }); await new Promise((ok) => { server = app.listen(0, () => { base = `http://localhost:${server.address().port}`; ok(); }); }); });
after(async () => { server.close(); await db.close(); });

test('TC-01 Student registers and logs in successfully', async () => {
  const reg = await call('POST', '/api/auth/register', { full_name: 'Test Student', reg_no: 'FA23-BSE-001', email: 'test@cui.edu.pk', password: 'secret123' });
  assert.equal(reg.status, 201);
  const login = await call('POST', '/api/auth/login', { email: 'test@cui.edu.pk', password: 'secret123' });
  assert.equal(login.status, 200);
  studentToken = login.data.token;
  const admin = await call('POST', '/api/auth/login', { email: 'admin@cui.edu.pk', password: 'Admin@123' });
  adminToken = admin.data.token;
  assert.equal(admin.data.user.role, 'admin');
});

test('TC-02 Student submits a complaint (status starts as Pending)', async () => {
  const r = await call('POST', '/api/complaints', { category_id: 4, title: 'Power outage in Lab 1', description: 'Electricity fails every afternoon.', location: 'Lab 1', priority: 'High' }, studentToken);
  assert.equal(r.status, 201);
  assert.equal(r.data.status, 'Pending');
  complaintId = r.data.id;
});

test('TC-03 NEGATIVE: complaint with empty title/short description is rejected', async () => {
  const r = await call('POST', '/api/complaints', { category_id: 1, title: '', description: 'abc', location: 'Room 1' }, studentToken);
  assert.equal(r.status, 400);
});

test('TC-04 NEGATIVE: login with wrong password is rejected', async () => {
  const r = await call('POST', '/api/auth/login', { email: 'test@cui.edu.pk', password: 'wrong' });
  assert.equal(r.status, 401);
});

test('TC-05 NEGATIVE: student cannot access admin endpoints (role-based access)', async () => {
  const r = await call('GET', '/api/admin/complaints', null, studentToken);
  assert.equal(r.status, 403);
  const noToken = await call('GET', '/api/admin/summary');
  assert.equal(noToken.status, 401);
});

test('TC-06 Admin views all complaints and filters by status', async () => {
  const all = await call('GET', '/api/admin/complaints', null, adminToken);
  assert.equal(all.status, 200);
  assert.ok(all.data.length >= 1);
  const filtered = await call('GET', '/api/admin/complaints?status=Resolved', null, adminToken);
  assert.equal(filtered.data.length, 0);
});

test('TC-07 Admin updates status and history is recorded', async () => {
  const u = await call('PATCH', `/api/admin/complaints/${complaintId}/status`, { status: 'In Progress', remarks: 'Electrician assigned' }, adminToken);
  assert.equal(u.status, 200);
  assert.equal(u.data.status, 'In Progress');
  const d = await call('GET', `/api/complaints/${complaintId}`, null, studentToken);
  assert.equal(d.data.history.length, 2);
});

test('TC-08 NEGATIVE: invalid status value is rejected', async () => {
  const r = await call('PATCH', `/api/admin/complaints/${complaintId}/status`, { status: 'Done!!' }, adminToken);
  assert.equal(r.status, 400);
});

test('TC-09 Admin generates complaint summary with correct totals', async () => {
  const s = await call('GET', '/api/admin/summary', null, adminToken);
  assert.equal(s.status, 200);
  assert.equal(s.data.total, 1);
  assert.equal(s.data.byStatus.find((x) => x.label === 'In Progress').count, 1);
});
