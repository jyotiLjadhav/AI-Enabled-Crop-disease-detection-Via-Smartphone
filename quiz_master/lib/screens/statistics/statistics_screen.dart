import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../../providers/auth_provider.dart';
import '../../providers/user_provider.dart';

class StatisticsScreen extends StatefulWidget {
  const StatisticsScreen({Key? key}) : super(key: key);

  @override
  State<StatisticsScreen> createState() => _StatisticsScreenState();
}

class _StatisticsScreenState extends State<StatisticsScreen> {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final user = Provider.of<AuthProvider>(context, listen: false).currentUser;
      if (user != null) {
        Provider.of<UserProvider>(context, listen: false).loadUserHistory(user.id!);
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Statistics')),
      body: Consumer<UserProvider>(
        builder: (context, userProvider, child) {
          if (userProvider.isLoading) return const Center(child: CircularProgressIndicator());
          
          final history = userProvider.quizHistory;
          if (history.isEmpty) return const Center(child: Text('No quiz history yet.'));
          
          int totalQuizzes = history.length;
          int totalScore = history.fold(0, (sum, item) => sum + item.score);
          double avgScore = totalScore / totalQuizzes;
          
          return ListView(
            padding: const EdgeInsets.all(16.0),
            children: [
              Card(
                child: Padding(
                  padding: const EdgeInsets.all(16.0),
                  child: Column(
                    children: [
                      const Text('Overall Performance', style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
                      const SizedBox(height: 20),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceAround,
                        children: [
                          _buildStatColumn('Quizzes', '$totalQuizzes'),
                          _buildStatColumn('Avg Score', avgScore.toStringAsFixed(1)),
                          _buildStatColumn('Total Score', '$totalScore'),
                        ],
                      ),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 20),
              const Text('Recent Quizzes', style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
              const SizedBox(height: 10),
              ...history.reversed.map((result) {
                return Card(
                  child: ListTile(
                    leading: CircleAvatar(child: Text(result.category[0].toUpperCase())),
                    title: Text(result.category),
                    subtitle: Text('Score: ${result.score} | Coins: +${result.coinsEarned}'),
                    trailing: Text('${(result.correctAnswers/result.totalQuestions*100).toStringAsFixed(0)}%'),
                  ),
                );
              }).toList(),
            ],
          );
        },
      ),
    );
  }

  Widget _buildStatColumn(String label, String value) {
    return Column(
      children: [
        Text(value, style: const TextStyle(fontSize: 24, fontWeight: FontWeight.bold, color: Colors.blue)),
        Text(label, style: const TextStyle(color: Colors.grey)),
      ],
    );
  }
}
