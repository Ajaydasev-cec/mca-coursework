<!DOCTYPE html>
<html>
<head><title>Indian Cricket Players</title></head>
<body>
    <h2>Indian Cricket Players</h2>
    <?php
    $players = ["Rohit Sharma", "Virat Kohli", "Jasprit Bumrah", "Vaibhav Suryavanshi"];

    echo "<table border='1'>";
    echo "<tr><th>Sl.No</th><th>Player Name</th></tr>";

    foreach ($players as $key => $name) {
        echo "<tr>";
        echo "<td>" . ($key + 1) . "</td>";
        echo "<td>$name</td>";
        echo "</tr>";
    }
    echo "</table>";
    ?>
</body>
</html>