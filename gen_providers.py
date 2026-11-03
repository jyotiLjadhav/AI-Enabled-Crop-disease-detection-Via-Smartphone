import os

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content.strip() + "\n")

# providers/auth_provider.dart
auth_provider = """
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../core/database/database_helper.dart';
import '../models/user_model.dart';

class AuthProvider extends ChangeNotifier {
  UserModel? _currentUser;
  bool _isLoading = false;

  UserModel? get currentUser => _currentUser;
  bool get isLoading => _isLoading;

  Future<void> checkLoginStatus() async {
    final prefs = await SharedPreferences.getInstance();
    int? userId = prefs.getInt('userId');
    if (userId != null) {
      _currentUser = await DatabaseHelper().getUserById(userId);
      notifyListeners();
    }
  }

  Future<bool> login(String email, String password, bool rememberMe) async {
    _isLoading = true;
    notifyListeners();

    _currentUser = await DatabaseHelper().getUser(email, password);
    
    if (_currentUser != null && rememberMe) {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setInt('userId', _currentUser!.id!);
    }

    _isLoading = false;
    notifyListeners();
    return _currentUser != null;
  }

  Future<bool> register(UserModel user) async {
    _isLoading = true;
    notifyListeners();

    try {
      int id = await DatabaseHelper().insertUser(user);
      _currentUser = await DatabaseHelper().getUserById(id);
      _isLoading = false;
      notifyListeners();
      return true;
    } catch (e) {
      _isLoading = false;
      notifyListeners();
      return false;
    }
  }

  Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('userId');
    _currentUser = null;
    notifyListeners();
  }
}
"""

# providers/quiz_provider.dart
quiz_provider = """
import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../models/question_model.dart';

class QuizProvider extends ChangeNotifier {
  List<QuestionModel> _questions = [];
  int _currentIndex = 0;
  int _score = 0;
  int _correctAnswers = 0;
  int _wrongAnswers = 0;
  int _skippedQuestions = 0;
  
  bool _isLoading = false;
  bool _hasAnswered = false;
  String _selectedOption = '';
  
  int _timeLeft = 30;
  Timer? _timer;

  List<QuestionModel> get questions => _questions;
  int get currentIndex => _currentIndex;
  int get score => _score;
  bool get isLoading => _isLoading;
  bool get hasAnswered => _hasAnswered;
  String get selectedOption => _selectedOption;
  int get timeLeft => _timeLeft;
  int get correctAnswers => _correctAnswers;
  int get wrongAnswers => _wrongAnswers;
  int get skippedQuestions => _skippedQuestions;
  
  QuestionModel get currentQuestion => _questions[_currentIndex];

  Future<void> loadQuestions(String category) async {
    _isLoading = true;
    _resetQuizState();
    notifyListeners();

    try {
      String jsonString = await rootBundle.loadString('assets/data/${category.toLowerCase()}.json');
      List<dynamic> jsonResponse = json.decode(jsonString);
      _questions = jsonResponse.map((data) => QuestionModel.fromJson(data)).toList();
      _questions.shuffle();
      if (_questions.length > 20) {
        _questions = _questions.sublist(0, 20); // Limit to 20 questions for a session
      }
      _startTimer();
    } catch (e) {
      print("Error loading questions: $e");
    }

    _isLoading = false;
    notifyListeners();
  }

  void _resetQuizState() {
    _currentIndex = 0;
    _score = 0;
    _correctAnswers = 0;
    _wrongAnswers = 0;
    _skippedQuestions = 0;
    _hasAnswered = false;
    _selectedOption = '';
    _timeLeft = 30;
    _timer?.cancel();
  }

  void _startTimer() {
    _timer?.cancel();
    _timeLeft = 30;
    _timer = Timer.periodic(const Duration(seconds: 1), (timer) {
      if (_timeLeft > 0) {
        _timeLeft--;
        notifyListeners();
      } else {
        _timer?.cancel();
        skipQuestion();
      }
    });
  }

  void submitAnswer(String selected) {
    if (_hasAnswered) return;
    
    _timer?.cancel();
    _hasAnswered = true;
    _selectedOption = selected;

    if (selected == currentQuestion.correctAnswer) {
      _correctAnswers++;
      _score += 10;
    } else {
      _wrongAnswers++;
    }
    
    notifyListeners();
  }

  void skipQuestion() {
    if (_hasAnswered) return;
    _timer?.cancel();
    _hasAnswered = true;
    _skippedQuestions++;
    notifyListeners();
  }

  bool nextQuestion() {
    if (_currentIndex < _questions.length - 1) {
      _currentIndex++;
      _hasAnswered = false;
      _selectedOption = '';
      _startTimer();
      notifyListeners();
      return true;
    }
    return false;
  }
  
  void stopTimer() {
    _timer?.cancel();
  }
  
  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }
}
"""

# providers/user_provider.dart
user_provider = """
import 'package:flutter/material.dart';
import '../core/database/database_helper.dart';
import '../models/quiz_result_model.dart';

class UserProvider extends ChangeNotifier {
  List<QuizResultModel> _quizHistory = [];
  bool _isLoading = false;

  List<QuizResultModel> get quizHistory => _quizHistory;
  bool get isLoading => _isLoading;

  Future<void> loadUserHistory(int userId) async {
    _isLoading = true;
    notifyListeners();
    
    _quizHistory = await DatabaseHelper().getQuizResults(userId);
    
    _isLoading = false;
    notifyListeners();
  }

  Future<void> saveQuizResult(QuizResultModel result) async {
    await DatabaseHelper().insertQuizResult(result);
    await DatabaseHelper().updateUserCoins(result.userId, result.coinsEarned);
    await loadUserHistory(result.userId);
  }
}
"""

# providers/theme_provider.dart
theme_provider = """
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ThemeProvider extends ChangeNotifier {
  bool _isDarkMode = false;
  
  bool get isDarkMode => _isDarkMode;

  ThemeProvider() {
    _loadTheme();
  }

  Future<void> _loadTheme() async {
    final prefs = await SharedPreferences.getInstance();
    _isDarkMode = prefs.getBool('isDarkMode') ?? false;
    notifyListeners();
  }

  Future<void> toggleTheme() async {
    _isDarkMode = !_isDarkMode;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool('isDarkMode', _isDarkMode);
    notifyListeners();
  }
}
"""

def main():
    base = "quiz_master/lib/"
    write_file(base + "providers/auth_provider.dart", auth_provider)
    write_file(base + "providers/quiz_provider.dart", quiz_provider)
    write_file(base + "providers/user_provider.dart", user_provider)
    write_file(base + "providers/theme_provider.dart", theme_provider)
    print("Providers generated successfully!")

if __name__ == "__main__":
    main()
