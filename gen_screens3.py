import os

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(content.strip() + "\n")

# screens/quiz/quiz_screen.dart
quiz = """
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/quiz_provider.dart';
import '../result/result_screen.dart';

class QuizScreen extends StatefulWidget {
  final String category;
  const QuizScreen({Key? key, required this.category}) : super(key: key);

  @override
  State<QuizScreen> createState() => _QuizScreenState();
}

class _QuizScreenState extends State<QuizScreen> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      Provider.of<QuizProvider>(context, listen: false).loadQuestions(widget.category);
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${widget.category} Quiz'),
        actions: [
          Consumer<QuizProvider>(
            builder: (context, quizProvider, child) {
              return Padding(
                padding: const EdgeInsets.only(right: 16.0),
                child: Center(
                  child: Text(
                    '${quizProvider.timeLeft}s',
                    style: TextStyle(
                      fontSize: 20, 
                      fontWeight: FontWeight.bold,
                      color: quizProvider.timeLeft <= 5 ? Colors.red : Colors.white,
                    ),
                  ),
                ),
              );
            },
          ),
        ],
      ),
      body: Consumer<QuizProvider>(
        builder: (context, quizProvider, child) {
          if (quizProvider.isLoading || quizProvider.questions.isEmpty) {
            return const Center(child: CircularProgressIndicator());
          }

          final question = quizProvider.currentQuestion;

          return Padding(
            padding: const EdgeInsets.all(16.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                LinearProgressIndicator(
                  value: (quizProvider.currentIndex + 1) / quizProvider.questions.length,
                  backgroundColor: Colors.grey[300],
                  color: Theme.of(context).colorScheme.primary,
                ),
                const SizedBox(height: 20),
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                  children: [
                    Text(
                      'Question ${quizProvider.currentIndex + 1}/${quizProvider.questions.length}',
                      style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                    ),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                      decoration: BoxDecoration(
                        color: Colors.orange,
                        borderRadius: BorderRadius.circular(12),
                      ),
                      child: Text(
                        question.difficulty,
                        style: const TextStyle(color: Colors.white, fontWeight: FontWeight.bold),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 20),
                Card(
                  elevation: 4,
                  child: Padding(
                    padding: const EdgeInsets.all(16.0),
                    child: Text(
                      question.question,
                      style: const TextStyle(fontSize: 20),
                    ),
                  ),
                ),
                const SizedBox(height: 20),
                ...['A', 'B', 'C', 'D'].map((optionLabel) {
                  String optionText = '';
                  if (optionLabel == 'A') optionText = question.optionA;
                  if (optionLabel == 'B') optionText = question.optionB;
                  if (optionLabel == 'C') optionText = question.optionC;
                  if (optionLabel == 'D') optionText = question.optionD;

                  Color getOptionColor() {
                    if (!quizProvider.hasAnswered) return Colors.white;
                    if (optionLabel == question.correctAnswer) return Colors.green.shade100;
                    if (quizProvider.selectedOption == optionLabel) return Colors.red.shade100;
                    return Colors.white;
                  }

                  Color getBorderColor() {
                    if (!quizProvider.hasAnswered) return Colors.grey;
                    if (optionLabel == question.correctAnswer) return Colors.green;
                    if (quizProvider.selectedOption == optionLabel) return Colors.red;
                    return Colors.grey;
                  }

                  return Padding(
                    padding: const EdgeInsets.only(bottom: 12.0),
                    child: InkWell(
                      onTap: () => quizProvider.submitAnswer(optionLabel),
                      child: Container(
                        padding: const EdgeInsets.all(16),
                        decoration: BoxDecoration(
                          color: getOptionColor(),
                          border: Border.all(color: getBorderColor(), width: 2),
                          borderRadius: BorderRadius.circular(12),
                        ),
                        child: Text('$optionLabel. $optionText', style: const TextStyle(fontSize: 16)),
                      ),
                    ),
                  );
                }).toList(),
                const Spacer(),
                if (quizProvider.hasAnswered)
                  Card(
                    color: Colors.blue.shade50,
                    child: Padding(
                      padding: const EdgeInsets.all(12.0),
                      child: Text(
                        'Explanation: ${question.explanation}',
                        style: TextStyle(color: Colors.blue.shade900),
                      ),
                    ),
                  ),
                const SizedBox(height: 20),
                ElevatedButton(
                  onPressed: () {
                    if (quizProvider.hasAnswered || quizProvider.timeLeft == 0) {
                      if (!quizProvider.nextQuestion()) {
                        quizProvider.stopTimer();
                        Navigator.pushReplacement(
                          context,
                          MaterialPageRoute(
                            builder: (_) => ResultScreen(category: widget.category),
                          ),
                        );
                      }
                    } else {
                      quizProvider.skipQuestion();
                    }
                  },
                  style: ElevatedButton.styleFrom(
                    padding: const EdgeInsets.symmetric(vertical: 16),
                  ),
                  child: Text(
                    quizProvider.hasAnswered || quizProvider.timeLeft == 0 ? 'Next Question' : 'Skip',
                    style: const TextStyle(fontSize: 18),
                  ),
                ),
              ],
            ),
          );
        },
      ),
    );
  }
}
"""

# screens/result/result_screen.dart
result = """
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
"""

def main():
    base = "quiz_master/lib/"
    write_file(base + "screens/quiz/quiz_screen.dart", quiz)
    write_file(base + "screens/result/result_screen.dart", result)
    print("Screens Part 3 generated successfully!")

if __name__ == "__main__":
    main()
