const app = require('./app');
const db = require('./db');
const PORT = process.env.PORT || 5000;

db.init().then(() => {
  app.listen(PORT, () => {
    console.log('CCMS running on http://localhost:' + PORT + ' (MongoDB database: ' + db.DB_NAME + ')');
  });
}).catch((error) => {
  console.error(
    '\n[!] Cannot connect to MongoDB. Start the local MongoDB Server service, then run again.\n    Connection: ' +
    db.MONGODB_URI + '\n    Details:',
    error.code || error.message,
  );
  process.exit(1);
});
