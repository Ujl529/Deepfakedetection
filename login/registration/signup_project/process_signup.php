<?php
// Handle form submission
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
  $username = $_POST['username'];
  $email = $_POST['email'];
  $password = $_POST['password'];

  // 1. Basic Validation (Add more robust checks):
  if (empty($username) || empty($email) || empty($password)) {
    echo "Please fill in all fields.";
    exit;
  }

  // 2. Sanitize Input (Protect against XSS):
  $username = htmlspecialchars($username, ENT_QUOTES);
  $email = htmlspecialchars($email, ENT_QUOTES);

  // 3. Hash Password for Security (Use a strong hashing algorithm like bcrypt):
  $hashedPassword = password_hash($password, PASSWORD_DEFAULT);

  // 4. Database Interaction (Connect to your database and insert the data):
  // ... (Connect to your database here)

  // Insert data into your users table (replace placeholders with your actual table and columns):
  $sql = "INSERT INTO users (username, email, password) VALUES ('$username', '$email', '$hashedPassword')";
  // Execute the SQL query

  // 5. Redirect (optional)
  // ... (Redirect to a success page or back to the signup page)
}
?>