<!DOCTYPE html>
<html>
<head><title>Registration Form</title></head>
<body>
    <h2>Registration Form</h2>
    <form method="post">
        Name: <input type="text" name="name"><br>
        Email: <input type="email" name="email"><br>
        Password: <input type="password" name="password"><br>
        <input type="submit" name="submit" value="Submit">
    </form>

    <?php
    if (isset($_POST['submit'])) {
        $name = $_POST['name'];
        $email = $_POST['email'];
        $password = $_POST['password'];

        if (empty($name)) {
            echo "Name is required <br>";
        }
        if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
            echo "Invalid email <br>";
        }
        if (strlen($password) < 6) {
            echo "Password must contain at least 6 characters <br>";
        }
        if (!empty($name) && filter_var($email, FILTER_VALIDATE_EMAIL) && strlen($password) >= 6) {
            echo "Registration Successful";
        }
    }
    ?>
</body>
</html>