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
