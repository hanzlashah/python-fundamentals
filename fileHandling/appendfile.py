
lines_data=["\nShivam\n","Gaurav\n","Kite\n"]
with open('./data/data1.txt','a') as f: #it is open append mod
    f.write("hanzla")
    f.writelines(lines_data)