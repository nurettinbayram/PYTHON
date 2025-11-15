from prettytable import PrettyTable

table = PrettyTable()

table.field_names = ["Program Language", "Package Manager"]
table.add_row(["Java", "Mvn"])
table.add_row(["Python", "PyPi"])
table.add_row(["JavaScript", "Npm"])
table.add_row(["ReactNative", "Npm"])
table.align = "l"
table.valig

print(table)