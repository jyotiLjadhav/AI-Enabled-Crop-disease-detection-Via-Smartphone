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
