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
