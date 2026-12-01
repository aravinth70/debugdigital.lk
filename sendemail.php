<html>
<script>
	function mysubmit(){
		document.getElementById('bankslip').submit();
	}
	</script>
<body  onload="mysubmit()">
<form id="bankslip" name="bankslip" method="post" action="contact.html">
</form>

<?php
    $to = 'digitalcentre@debugisp.com';
    $name = $_POST["name"];
    $email= $_POST["email"];
	$phone= $_POST["phone"];
	$subject= $_POST["subject"];
    $text= $_POST["message"];
    


    $headers = 'MIME-Version: 1.0' . "\r\n";
    $headers .= "From: " . $email . "\r\n"; // Sender's E-mail
    $headers .= 'Content-type: text/html; charset=iso-8859-1' . "\r\n";

    $message ='<table style="width:100%">
        <tr>
            <td>'.$name.'</td>
        </tr>
        <tr><td>Email: '.$email.'</td></tr>
        <tr><td>phone: '.$phone.'</td></tr>
        <tr><td>Text: '.$subject.'</td></tr>
		<tr><td>Text: '.$text.'</td></tr>
        
    </table>';

    if (@mail($to, $email, $message, $headers))
    {
        echo 'The message has been sent.';
    }else{
        echo 'failed';
    }

?>
</body>
</html>
