param(
    [Parameter(Mandatory=$true)]
    [string]$SmtpServer,

    [Parameter(Mandatory=$true)]
    [int]$Port
)

$from = "test.sender@example.com"
$to = "test.recipient@example.com"
$subject = "SMTP Gateway Test"
$body = "This is a test email to verify the SMTP to Webhook gateway."

try {
    Send-MailMessage -From $from -To $to -Subject $subject -Body $body -SmtpServer $SmtpServer -Port $Port
    Write-Host "Test email sent successfully to $SmtpServer`:$Port"
}
catch {
    Write-Host "Error sending email: $_"
}
