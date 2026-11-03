import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/quiz_provider.dart';
import '../../providers/auth_provider.dart';
import '../../providers/user_provider.dart';
import '../../models/quiz_result_model.dart';
import '../home/home_screen.dart';
import 'package:flutter_animate/flutter_animate.dart';

class ResultScreen extends StatefulWidget {
  final String category;
  const ResultScreen({Key? key, required this.category}) : super(key: key);

  @override
  State<ResultScreen> createState() => _ResultScreenState();
}

class _ResultScreenState extends State<ResultScreen> {
  @override
  void initState() {
    super.initState();
    _saveResult();
  }

  Future<void> _saveResult() async {
    final quizProvider = Provider.of<QuizProvider>(context, listen: false);
    final authProvider = Provider.of<AuthProvider>(context, listen: false);
    final userProvider = Provider.of<UserProvider>(context, listen: false);
    
    if (authProvider.currentUser != null) {
      QuizResultModel result = QuizResultModel(
        userId: authProvider.currentUser!.id!,
        category: widget.category,
        totalQuestions: quizProvider.questions.length,
        correctAnswers: quizProvider.correctAnswers,
        wrongAnswers: quizProvider.wrongAnswers,
        skippedQuestions: quizProvider.skippedQuestions,
        score: quizProvider.score,
        timeTaken: "Completed",
        coinsEarned: quizProvider.score ~/ 2,
        date: DateTime.now().toString(),
      );
      await userProvider.saveQuizResult(result);
      await authProvider.checkLoginStatus(); // reload user data
    }
  }

  @override
  Widget build(BuildContext context) {
    final quizProvider = Provider.of<QuizProvider>(context, listen: false);
    final total = quizProvider.questions.length;
    final percentage = (quizProvider.correctAnswers / total) * 100;
    
    String message = "Good Job!";
    if (percentage == 100) message = "Perfect!";
    else if (percentage < 50) message = "Needs Improvement";

    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(24.0),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                const Text('Quiz Completed!', style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold)),
                const SizedBox(height: 10),
                Text(message, style: const TextStyle(fontSize: 22, color: Colors.blue)),
                const SizedBox(height: 30),
                Stack(
                  alignment: Alignment.center,
                  children: [
                    SizedBox(
                      width: 150,
                      height: 150,
                      child: CircularProgressIndicator(
                        value: percentage / 100,
                        strokeWidth: 12,
                        backgroundColor: Colors.grey.shade300,
                        color: percentage > 50 ? Colors.green : Colors.orange,
                      ),
                    ),
                    Text('${percentage.toStringAsFixed(0)}%', style: const TextStyle(fontSize: 32, fontWeight: FontWeight.bold)),
                  ],
                ).animate().scale(duration: 500.ms),
                const SizedBox(height: 40),
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                  children: [
                    _buildStat('Score', '${quizProvider.score}', Colors.blue),
                    _buildStat('Correct', '${quizProvider.correctAnswers}', Colors.green),
                    _buildStat('Wrong', '${quizProvider.wrongAnswers}', Colors.red),
                    _buildStat('Coins', '+${quizProvider.score ~/ 2}', Colors.amber),
                  ],
                ),
                const SizedBox(height: 40),
                ElevatedButton(
                  onPressed: () {
                    Navigator.pushAndRemoveUntil(context, MaterialPageRoute(builder: (_) => const HomeScreen()), (route) => false);
                  },
                  style: ElevatedButton.styleFrom(minimumSize: const Size(double.infinity, 50)),
                  child: const Text('Back to Home'),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _buildStat(String title, String value, Color color) {
    return Column(
      children: [
        Text(value, style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold, color: color)),
        Text(title, style: const TextStyle(fontSize: 16)),
      ],
    );
  }
}
