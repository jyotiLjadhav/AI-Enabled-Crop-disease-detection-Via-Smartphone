import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart';
import '../../models/user_model.dart';
import '../../models/quiz_result_model.dart';

class DatabaseHelper {
  static final DatabaseHelper _instance = DatabaseHelper._internal();
  factory DatabaseHelper() => _instance;
  DatabaseHelper._internal();

  static Database? _database;

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDb();
    return _database!;
  }

  Future<Database> _initDb() async {
    String path = join(await getDatabasesPath(), 'quizmaster.db');
    return await openDatabase(
      path,
      version: 1,
      onCreate: _onCreate,
    );
  }

  Future<void> _onCreate(Database db, int version) async {
    await db.execute('''
      CREATE TABLE users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullName TEXT,
        email TEXT UNIQUE,
        mobileNumber TEXT,
        password TEXT,
        coins INTEGER DEFAULT 0,
        level INTEGER DEFAULT 1,
        dailyStreak INTEGER DEFAULT 1
      )
    ''');
    
    await db.execute('''
      CREATE TABLE quiz_results(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        userId INTEGER,
        category TEXT,
        totalQuestions INTEGER,
        correctAnswers INTEGER,
        wrongAnswers INTEGER,
        skippedQuestions INTEGER,
        score INTEGER,
        timeTaken TEXT,
        coinsEarned INTEGER,
        date TEXT
      )
    ''');
    
    await db.execute('''
      CREATE TABLE achievements(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        userId INTEGER,
        badgeName TEXT
      )
    ''');
  }
  
  // User Operations
  Future<int> insertUser(UserModel user) async {
    final db = await database;
    return await db.insert('users', user.toMap());
  }

  Future<UserModel?> getUser(String email, String password) async {
    final db = await database;
    final List<Map<String, dynamic>> maps = await db.query(
      'users',
      where: 'email = ? AND password = ?',
      whereArgs: [email, password],
    );
    if (maps.isNotEmpty) {
      return UserModel.fromMap(maps.first);
    }
    return null;
  }
  
  Future<UserModel?> getUserById(int id) async {
    final db = await database;
    final List<Map<String, dynamic>> maps = await db.query(
      'users',
      where: 'id = ?',
      whereArgs: [id],
    );
    if (maps.isNotEmpty) {
      return UserModel.fromMap(maps.first);
    }
    return null;
  }
  
  Future<int> updateUserCoins(int id, int coins) async {
    final db = await database;
    return await db.rawUpdate('UPDATE users SET coins = coins + ? WHERE id = ?', [coins, id]);
  }

  // Quiz Results Operations
  Future<int> insertQuizResult(QuizResultModel result) async {
    final db = await database;
    return await db.insert('quiz_results', result.toMap());
  }
  
  Future<List<QuizResultModel>> getQuizResults(int userId) async {
    final db = await database;
    final List<Map<String, dynamic>> maps = await db.query(
      'quiz_results',
      where: 'userId = ?',
      whereArgs: [userId],
    );
    return List.generate(maps.length, (i) => QuizResultModel.fromMap(maps[i]));
  }
}
