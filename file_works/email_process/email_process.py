email_path="python-works//file_works//email_process//email.text"
gmail_path="python-works//file_works//email_process//gmail.text"
yahoo_path="python-works//file_works//email_process/yahoo.text"
upstock_path="python-works//file_works//email_process//upstock.text"

fr_email=open(email_path,"r")
fw_gmail=open(gmail_path,"w")
fw_yahoo=open(yahoo_path,"w")
fw_upstock=open(upstock_path,"w")

for line in fr_email:
    mail_id=line.rstrip("/n")
    if mail_id.endswith("@upstock.com"):
        fw_upstock.write(mail_id+"/n")
    elif mail_id.endswith("@gmail.com"):
        fw_gmail.write(mail_id+"/n")
    elif mail_id.endswith("@yahoo.com"):
        fw_yahoo.write(mail_id+"/n")

print("program end")        

