# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
barcodes = []

with open("input.txt", "r") as f:
    # Part 1
    barcodes = [barcode.strip() for barcode in f]
    # Part 2
    barcodes2 = "".join(barcodes)
    
    
colors = ["r", "o", "y", "g", "b", "v"]
num_instructions = 0

    
def chunks_are_equal(chunks):
    for chunk in chunks:
         for chunk2 in chunks:
            for i in range(min(len(chunk), len(chunk2))):
                if chunk2[i] != chunk[i] and chunk2[i] != "?" and chunk[i] != "?":
                    return False
                
    return True
    
def find_lowest_number_of_instructions(barcode):
    global num_instructions
    for n in range(1,len(barcode) + 1):
        chunks = [barcode[i:i + n] for i in range(0, len(barcode), n)]
        
        if chunks_are_equal(chunks):
            num_instructions += n
            break
    
# Part 1 
# for barcode in barcodes: 
#     find_lowest_number_of_instructions(barcode)
    
# Part 2
find_lowest_number_of_instructions(barcodes2)
    

print("Total instructions:", num_instructions)