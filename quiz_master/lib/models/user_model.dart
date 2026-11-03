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
