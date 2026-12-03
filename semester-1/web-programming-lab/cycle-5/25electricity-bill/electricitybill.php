<!DOCTYPE html>
<html>
<head><title>Electricity Bill Calculator</title></head>
<body>
    <h2>Electricity Bill Calculator</h2>
    <form method="post">
        Enter Units: <input type="number" name="units" min="0" required>
        <input type="submit" name="submit" value="Calculate">
    </form>

    <?php
    if (isset($_POST['submit'])) {
        $units = $_POST['units'];

        if ($units <= 100) {
            $bill = $units * 1.5;
        } elseif ($units <= 200) {
            $bill = (100 * 1.5) + (($units - 100) * 2.5);
        } else {
            $bill = (100 * 1.50) + (100 * 2.50) + (($units - 200) * 4.00);
        }

        echo "<h3>Units Consumed: $units</h3>";
        echo "<h3>Electricity Bill: Rs. " . number_format($bill, 2) . "</h3>";
    }
    ?>
</body>
</html>