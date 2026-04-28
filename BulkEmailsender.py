import smtplib
from email.message import EmailMessage

# ------------------------------------------
# Function : send_emails
# ------------------------------------------

def send_email(sender,app_password,received,subject,body):
     
    msg = EmailMessage() 
    
    msg["From"] = sender
    msg["To"] = received
    msg["Subject"] = subject
    
    msg.set_content(body)
    
    smtp = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    smtp.login(sender,app_password)
    
    smtp.send_message(msg)
    
    smtp.quit()

# -------------------------------------------
# Function : Main
# Description : Driver code
# -------------------------------------------

def main():
    sender_email = "dashananrawan241@gmail.com" 

    app_password = "gigk ppfu rksm lxow"
    
    received_email = ["animeworldvideo93@gmail.com","rohand172315@gmail.com"]

    subject = "Test Main from python script"
    
    body = """ Jay Ganesh,
    This is a test email send using python 
    
    Regards
    Rohan Dhumal
    """
    for email in received_email:
        send_email(sender_email,app_password,email,subject,body)
    print("Mail sent Successfully")
    
if __name__ == '__main__':
    main()
    
    
