import os

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content.strip() + "\n")

# core/constants/app_constants.dart
constants = """
import 'package:flutter/material.dart';

class AppConstants {
  static const Color primaryColor = Color(0xFF6200EA);
  static const Color secondaryColor = Color(0xFF03DAC5);
  static const Color backgroundColor = Color(0xFFF3F4F6);
  static const Color cardColor = Colors.white;
  static const Color textColor = Color(0xFF212121);
  
  static const Color correctColor = Colors.green;
  static const Color wrongColor = Colors.red;
}
"""

# core/theme/app_theme.dart
theme = """
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../constants/app_constants.dart';

class AppTheme {
  static ThemeData get lightTheme {
    return ThemeData(
      useMaterial3: true,
      colorScheme: ColorScheme.fromSeed(seedColor: AppConstants.primaryColor),
      scaffoldBackgroundColor: AppConstants.backgroundColor,
      textTheme: GoogleFonts.poppinsTextTheme(),
      appBarTheme: const AppBarTheme(
        backgroundColor: AppConstants.primaryColor,
        foregroundColor: Colors.white,
        centerTitle: true,
      ),
    );
  }
  
  static ThemeData get darkTheme {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.dark,
      colorScheme: ColorScheme.fromSeed(
        seedColor: AppConstants.primaryColor,
        brightness: Brightness.dark,
      ),
      textTheme: GoogleFonts.poppinsTextTheme(ThemeData.dark().textTheme),
    );
  }
}
"""

# core/database/database_helper.dart
db_helper = """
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
"""

# models/user_model.dart
user_model = """
class UserModel {
  final int? id;
  final String fullName;
  final String email;
  final String mobileNumber;
  final String password;
  final int coins;
  final int level;
  final int dailyStreak;

  UserModel({
    this.id,
    required this.fullName,
    required this.email,
    required this.mobileNumber,
    required this.password,
    this.coins = 0,
    this.level = 1,
    this.dailyStreak = 1,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'fullName': fullName,
      'email': email,
      'mobileNumber': mobileNumber,
      'password': password,
      'coins': coins,
      'level': level,
      'dailyStreak': dailyStreak,
    };
  }

  factory UserModel.fromMap(Map<String, dynamic> map) {
    return UserModel(
      id: map['id'],
      fullName: map['fullName'],
      email: map['email'],
      mobileNumber: map['mobileNumber'],
      password: map['password'],
      coins: map['coins'] ?? 0,
      level: map['level'] ?? 1,
      dailyStreak: map['dailyStreak'] ?? 1,
    );
  }
}
"""

# models/question_model.dart
question_model = """
class QuestionModel {
  final String id;
  final String category;
  final String difficulty;
  final String question;
  final String optionA;
  final String optionB;
  final String optionC;
  final String optionD;
  final String correctAnswer;
  final String explanation;

  QuestionModel({
    required this.id,
    required this.category,
    required this.difficulty,
    required this.question,
    required this.optionA,
    required this.optionB,
    required this.optionC,
    required this.optionD,
    required this.correctAnswer,
    required this.explanation,
  });

  factory QuestionModel.fromJson(Map<String, dynamic> json) {
    return QuestionModel(
      id: json['id'],
      category: json['category'],
      difficulty: json['difficulty'],
      question: json['question'],
      optionA: json['optionA'],
      optionB: json['optionB'],
      optionC: json['optionC'],
      optionD: json['optionD'],
      correctAnswer: json['correctAnswer'],
      explanation: json['explanation'],
    );
  }
}
"""

# models/quiz_result_model.dart
quiz_result_model = """
class QuizResultModel {
  final int? id;
  final int userId;
  final String category;
  final int totalQuestions;
  final int correctAnswers;
  final int wrongAnswers;
  final int skippedQuestions;
  final int score;
  final String timeTaken;
  final int coinsEarned;
  final String date;

  QuizResultModel({
    this.id,
    required this.userId,
    required this.category,
    required this.totalQuestions,
    required this.correctAnswers,
    required this.wrongAnswers,
    required this.skippedQuestions,
    required this.score,
    required this.timeTaken,
    required this.coinsEarned,
    required this.date,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'userId': userId,
      'category': category,
      'totalQuestions': totalQuestions,
      'correctAnswers': correctAnswers,
      'wrongAnswers': wrongAnswers,
      'skippedQuestions': skippedQuestions,
      'score': score,
      'timeTaken': timeTaken,
      'coinsEarned': coinsEarned,
      'date': date,
    };
  }

  factory QuizResultModel.fromMap(Map<String, dynamic> map) {
    return QuizResultModel(
      id: map['id'],
      userId: map['userId'],
      category: map['category'],
      totalQuestions: map['totalQuestions'],
      correctAnswers: map['correctAnswers'],
      wrongAnswers: map['wrongAnswers'],
      skippedQuestions: map['skippedQuestions'],
      score: map['score'],
      timeTaken: map['timeTaken'],
      coinsEarned: map['coinsEarned'],
      date: map['date'],
    );
  }
}
"""

def main():
    base = "quiz_master/lib/"
    write_file(base + "core/constants/app_constants.dart", constants)
    write_file(base + "core/theme/app_theme.dart", theme)
    write_file(base + "core/database/database_helper.dart", db_helper)
    write_file(base + "models/user_model.dart", user_model)
    write_file(base + "models/question_model.dart", question_model)
    write_file(base + "models/quiz_result_model.dart", quiz_result_model)
    print("Core and Models generated successfully!")

if __name__ == "__main__":
    main()
