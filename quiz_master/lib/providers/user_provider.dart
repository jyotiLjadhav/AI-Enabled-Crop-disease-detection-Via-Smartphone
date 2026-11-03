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
