<!DOCTYPE html>
<html>
<head><title>Factorial</title></head>
<body>
    <form method="post">
        Enter a number: <input type="number" name="num">
        <input type="submit" value="Find Factorial">
    </form>

    <?php
    if (isset($_POST['num'])) {
        $n = $_POST['num'];
        $fact = 1;
        for ($i = 1; $i <= $n; $i++) {
            $fact = $fact * $i;
        }
        echo "Factorial of $n is $fact";
    }
    ?>
</body>
</html>