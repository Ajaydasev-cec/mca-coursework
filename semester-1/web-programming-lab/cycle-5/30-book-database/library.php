
<?php
$conn = mysqli_connect("localhost", "root", "", "library");

if (!$conn) {
    die("Connection failed");
}

if (isset($_POST['insert'])) {
    $a = $_POST['accession'];
    $t = $_POST['title'];
    $au = $_POST['authors'];
    $e = $_POST['edition'];
    $p = $_POST['publisher'];

    $sql = "INSERT INTO book VALUES ('$a', '$t', '$au', '$e', '$p')";

    if (mysqli_query($conn, $sql)) {
        $message = "Book inserted successfully!";
    } else {
        $message = "Book already exists or insertion failed!";
    }
}
?>

<h2>Book Information</h2>

<form method="POST">
    Accession Number: <input type="number" name="accession" required><br><br>
    Title: <input type="text" name="title" required><br><br>
    Authors: <input type="text" name="authors" required><br><br>
    Edition: <input type="text" name="edition" required><br><br>
    Publisher: <input type="text" name="publisher" required><br><br>

    <input type="submit" name="insert" value="Insert Book">
</form>

<?php
if (isset($message)) {
    echo "<p>$message</p>";
}
?>

<hr>

<h2>Search Book</h2>

<form method="POST">
    Enter Title: <input type="text" name="search" required>
    <input type="submit" name="find" value="Search">
</form>

<?php
if (isset($_POST['find'])) {
    $title = $_POST['search'];

    $sql = "SELECT * FROM book WHERE title LIKE '%$title%'";
    $result = mysqli_query($conn, $sql);

    if (mysqli_num_rows($result) > 0) {

        echo "<h2>Book Search Results</h2>";
        echo "<table border='1' cellpadding='10'>";

        echo "<tr>
                <th>Accession</th>
                <th>Title</th>
                <th>Authors</th>
                <th>Edition</th>
                <th>Publisher</th>
              </tr>";

        while ($row = mysqli_fetch_assoc($result)) {
            echo "<tr>";
            echo "<td>".$row['accession']."</td>";
            echo "<td>".$row['title']."</td>";
            echo "<td>".$row['authors']."</td>";
            echo "<td>".$row['edition']."</td>";
            echo "<td>".$row['publisher']."</td>";
            echo "</tr>";
        }

        echo "</table>";
    }
    else {
        echo "<p>No such books found!</p>";
    }
}

mysqli_close($conn);
?>
