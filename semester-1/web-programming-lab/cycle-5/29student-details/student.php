<!DOCTYPE html>
<html>
<head>
    <title>Student Details</title>
</head>
<body>

<h2>Student Details</h2>

<form method="post" action="">

    Name:
    <input type="text" name="name" required><br><br>

    Email ID:
    <input type="email" name="email" required><br><br>

    Address:
    <textarea name="address"></textarea><br><br>

    Gender:
    <input type="radio" name="gender" value="Male"> Male
    <input type="radio" name="gender" value="Female"> Female
    <input type="radio" name="gender" value="Other"> Other
    <br><br>

    Date of Birth:
    <input type="date" name="dob"><br><br>

    <input type="submit" name="submit" value="Submit">

</form>

<?php

if(isset($_REQUEST['submit']))
{
    echo "<h2>Student Details</h2>";

    echo "Name: " . $_REQUEST['name'] . "<br>";
    echo "Email ID: " . $_REQUEST['email'] . "<br>";
    echo "Address: " . $_REQUEST['address'] . "<br>";
    echo "Gender: " . $_REQUEST['gender'] . "<br>";
    echo "Date of Birth: " . $_REQUEST['dob'] . "<br>";
}

?>

</body>
</html>