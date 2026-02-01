import csv

customers = open('sales.csv', 'r', )

csv_file = csv.reader(customers, delimiter =',')

outfile = open('salesreportFINAL.csv', 'w')

outfile.write('Customer ID,Total\n')

next(csv_file)

for row in csv_file:
    CustomerID = row[0]
    SubTotal = float(row[3])
    TaxAmt = float(row[4])
    Freight = float(row[5])

    Total = SubTotal +  TaxAmt + Freight

    outfile.write( CustomerID + "," + f"{Total:.2f}\n")

outfile.close()