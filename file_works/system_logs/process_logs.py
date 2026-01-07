all_logs = "python-works/file_works/system_logs/all_logs.text"
error_logs = "python-works/file_works/system_logs/error_logs.text"
warning_logs = "python-works/file_works/system_logs/warning_logs.text"
info_logs = "python-works/file_works/system_logs/info_logs.text"

fr_logs = open(all_logs, "r")
fw_error = open(error_logs, "w")
fw_warning = open(warning_logs, "w")
fw_info = open(info_logs, "w")

def write_data(file, data):
    file.write(data + "\n")

for line in fr_logs:
    parts = line.rstrip("\n").split(" ")
    log_type = parts[0].lower()  
    
    if log_type == "error":
        write_data(fw_error, line)
    elif log_type == "warning":
        write_data(fw_warning, line)
    elif log_type == "info":
        write_data(fw_info, line)
