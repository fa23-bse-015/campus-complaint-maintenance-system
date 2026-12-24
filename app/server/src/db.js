// Local MongoDB data layer. Complaint history is embedded so status changes
// and their history entries are written atomically in one document.
const { MongoClient } = require('mongodb');
const bcrypt = require('bcryptjs');

const MONGODB_URI = process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017';
const DB_NAME = process.env.DB_NAME || 'ccms_db';
const CATEGORIES = ['Classroom', 'Laboratory', 'Furniture', 'Electricity', 'Internet Connectivity'];

let client;
let database;

function collection(name) {
  if (!database) throw new Error('MongoDB has not been initialized');
  return database.collection(name);
}

async function nextId(name) {
  const result = await collection('_counters').findOneAndUpdate(
    { _id: name },
    { $inc: { seq: 1 } },
    { upsert: true, returnDocument: 'after', includeResultMetadata: false },
  );
  const seq = result && (result.seq ?? result.value?.seq);
  if (!Number.isSafeInteger(seq)) throw new Error('Could not allocate a numeric ID for ' + name);
  return seq;
}

async function syncCounter(name, sourceCollection) {
  const last = await sourceCollection.findOne({}, { projection: { _id: 1 }, sort: { _id: -1 } });
  const max = typeof last?._id === 'number' ? last._id : 0;
  await collection('_counters').updateOne({ _id: name }, { $max: { seq: max } }, { upsert: true });
}

async function init({ fresh = false, defaults = true } = {}) {
  if (client) await close();
  client = new MongoClient(MONGODB_URI, { serverSelectionTimeoutMS: 5000 });
  await client.connect();
  database = client.db(DB_NAME);

  if (fresh) await database.dropDatabase();

  const users = collection('users');
  const categories = collection('categories');
  const complaints = collection('complaints');
  const counters = collection('_counters');

  await Promise.all([
    users.createIndex({ email: 1 }, { unique: true }),
    categories.createIndex({ name: 1 }, { unique: true }),
    complaints.createIndex({ student_id: 1, _id: -1 }),
    complaints.createIndex({ status: 1, category_id: 1, priority: 1 }),
  ]);

  await Promise.all([
    syncCounter('users', users),
    syncCounter('categories', categories),
    syncCounter('complaints', complaints),
  ]);
  const latestHistory = await complaints.aggregate([
    { $unwind: '$history' },
    { $group: { _id: null, max: { $max: '$history.id' } } },
  ]).next();
  await counters.updateOne(
    { _id: 'status_history' },
    { $max: { seq: Number(latestHistory?.max || 0) } },
    { upsert: true },
  );

  if (defaults) {
    for (const name of CATEGORIES) {
      if (!(await categories.findOne({ name }, { projection: { _id: 1 } }))) {
        await categories.insertOne({ _id: await nextId('categories'), name });
      }
    }

    const admin = await users.findOne({ email: 'admin@cui.edu.pk' }, { projection: { _id: 1 } });
    if (!admin) {
      await users.insertOne({
        _id: await nextId('users'),
        full_name: 'System Administrator',
        reg_no: null,
        email: 'admin@cui.edu.pk',
        password_hash: bcrypt.hashSync('Admin@123', 10),
        role: 'admin',
        created_at: new Date(),
      });
    }
  }

  return database;
}

async function close() {
  if (client) await client.close();
  client = null;
  database = null;
}

module.exports = { init, close, collection, nextId, DB_NAME, MONGODB_URI, CATEGORIES };
