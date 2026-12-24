// Import the converted local demo snapshot into MongoDB.
const path = require('path');
const db = require('./db');
const seed = require(path.resolve(__dirname, '../../../database/ccms_seed.json'));

const asDate = (value) => new Date(value.replace(' ', 'T') + 'Z');

(async () => {
  try {
    await db.init({ defaults: false });

    const categoryCollection = db.collection('categories');
    const userCollection = db.collection('users');
    const complaintCollection = db.collection('complaints');
    const categoryIds = new Map();
    const userIds = new Map();

    for (const source of seed.categories) {
      let category = await categoryCollection.findOne({ name: source.name });
      if (!category) {
        const id = await db.nextId('categories');
        await categoryCollection.insertOne({ _id: id, name: source.name });
        category = { _id: id, name: source.name };
      }
      categoryIds.set(source.id, category._id);
    }

    for (const source of seed.users) {
      let user = await userCollection.findOne({ email: source.email });
      if (!user) {
        const id = await db.nextId('users');
        const document = {
          _id: id,
          full_name: source.full_name,
          reg_no: source.reg_no,
          email: source.email,
          password_hash: source.password_hash,
          role: source.role,
          created_at: asDate(source.created_at),
        };
        await userCollection.insertOne(document);
        user = document;
      }
      userIds.set(source.id, user._id);
    }

    if ((await complaintCollection.countDocuments()) === 0) {
      const complaintIds = new Map();
      for (const source of seed.complaints) {
        complaintIds.set(source.id, await db.nextId('complaints'));
      }

      const histories = new Map();
      for (const source of seed.status_history) {
        const complaintId = complaintIds.get(source.complaint_id);
        if (!complaintId) continue;
        const entry = {
          id: await db.nextId('status_history'),
          complaint_id: complaintId,
          old_status: source.old_status,
          new_status: source.new_status,
          remarks: source.remarks,
          changed_by: userIds.get(source.changed_by),
          changed_at: asDate(source.changed_at),
        };
        const items = histories.get(source.complaint_id) || [];
        items.push(entry);
        histories.set(source.complaint_id, items);
      }

      for (const source of seed.complaints) {
        await complaintCollection.insertOne({
          _id: complaintIds.get(source.id),
          student_id: userIds.get(source.student_id),
          category_id: categoryIds.get(source.category_id),
          title: source.title,
          description: source.description,
          location: source.location,
          priority: source.priority,
          status: source.status,
          created_at: asDate(source.created_at),
          updated_at: asDate(source.updated_at),
          history: histories.get(source.id) || [],
        });
      }
    }

    console.log('MongoDB demo data ready. Student: student@cui.edu.pk / Student@123 | Admin: admin@cui.edu.pk / Admin@123');
  } catch (error) {
    console.error('Seed failed - is the local MongoDB service running?', error.code || error.message);
    process.exitCode = 1;
  } finally {
    await db.close();
  }
})();
