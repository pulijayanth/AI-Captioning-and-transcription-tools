<?php
error_reporting(E_ALL);
ini_set('display_errors', 1);

// Database connection
$host = "localhost";
$port = "5432";
$dbname = "transcription_db";
$user = "your_username"; // Replace with your PostgreSQL username
$password = "your_password"; // Replace with your PostgreSQL password

$conn = pg_connect("host=$host port=$port dbname=$dbname user=$user password=$password");

if (!$conn) {
    die("Connection failed: " . pg_last_error());
}

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (isset($_FILES['file'])) {
        $uploadDir = 'uploads/';
        $uploadFile = $uploadDir . basename($_FILES['file']['name']);

        if (move_uploaded_file($_FILES['file']['tmp_name'], $uploadFile)) {
            // Process the uploaded file
            // For example, you can call a Python script to transcribe the file
            $output = shell_exec("python transcribe.py " . escapeshellarg($uploadFile));
            $transcription = $output;

            // Insert transcription into database
            $query = "INSERT INTO transcriptions (filename, transcription) VALUES ($1, $2)";
            $result = pg_query_params($conn, $query, array($uploadFile, $transcription));

            if ($result) {
                echo json_encode(['transcription' => $transcription]);
            } else {
                echo json_encode(['error' => 'Database insert failed']);
            }
        } else {
            echo json_encode(['error' => 'File upload failed']);
        }
    } else {
        echo json_encode(['error' => 'No file uploaded']);
    }
} else {
    echo json_encode(['error' => 'Invalid request method']);
}

pg_close($conn);
?>
