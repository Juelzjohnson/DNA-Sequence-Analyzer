#DNA Mutation Analyzer
# Juelz Johnson
# CIS 1051 Final Project
#This program identifies mutations in DNA


print("===== DNA SEQUENCE ANALYZER =====")
print("What would you like to explore?")
print("1. Genetic mutations")
print("2. Are humans really similar to bananas?")

choice = input("Enter your selection (1 or 2): ")

if choice != "1" and choice != "2":
    print("Invalid selection")
    quit()



                                    #Checks if the DNA sequence is valid
def validDNA(sequence):
    for nucleotide in sequence:
        if nucleotide not in "ATGC":
            return False
    return True

                                    # selects and reads file based on selection
if choice == "1":
    referenceFile = open("reference.txt", "r")
    sampleFile = open("sample.txt", "r")

else:
    referenceFile = open("human.txt", "r")
    sampleFile = open("banana.txt", "r")

referenceDNA = referenceFile.read()
referenceFile.close()

sampleDNA = sampleFile.read()
sampleFile.close()

                                    # Removes whitespace and captializes characters
referenceDNA = referenceDNA.strip().upper()
sampleDNA = sampleDNA.strip().upper()

                                    # Checks for invalid or empty sequences,unequal lengths, or incomplete codons
if not validDNA(referenceDNA) or not validDNA(sampleDNA):
    print("Error: DNA sequence may only contain A, T, G and C.")
    quit()

if len(referenceDNA) == 0 or len(sampleDNA) == 0:
    print("Error: DNA sequences cannot be empty")
    quit()

    #limitation 1
if len(referenceDNA)!= len(sampleDNA):
    print("Error: DNA sequences must be the same length.")
    quit()

    #limitation 2
if len(referenceDNA) % 3 !=0:
    print("Error: DNA sequences must contain complete codons.")
    quit()


print("DNA Mutation Analyzer")
print("reference length:", len(referenceDNA))
print("sample length:", len(sampleDNA))

                                    # Compares nucleotides to identify and count substitutions
mutationCount = 0

#limitation 3
if choice == "1":
    for i in range(len(referenceDNA)): #strength 1
        if referenceDNA[i] != sampleDNA[i]:
            mutationCount += 1
            print("Mutation at position:", i + 1)
            print(referenceDNA[i], "to", sampleDNA[i])

    print("Total mutations:", mutationCount)



                                    # Dictionary containing all 64 coding DNA codons and corresponding amino acids/stop signals
#limitation 4 and strength 2
codons = {
    "TTT": "Phenylalanine",
    "TTC": "Phenylalanine",
    "TTA": "Leucine",
    "TTG": "Leucine",
    
    "TCT": "Serine",
    "TCC": "Serine",
    "TCA": "Serine",
    "TCG": "Serine",

    "TAT": "Tyrosine",
    "TAC": "Tyrosine",
    "TAA": "STOP",
    "TAG": "STOP",

    "TGT": "Cysteine",
    "TGC": "Cysteine",
    "TGA": "STOP",
    "TGG": "Tryptophan",

    "CTT": "Leucine",
    "CTC": "Leucine",
    "CTA": "Leucine",
    "CTG": "Leucine",

    "CCT": "Proline",
    "CCC": "Proline",
    "CCA": "Proline",
    "CCG": "Proline",

    "CAT": "Histidine",
    "CAC": "Histidine",
    "CAA": "Glutamine",
    "CAG": "Glutamine",



    "CGT": "Arginine",
    "CGC": "Arginine",
    "CGA": "Arginine",
    "CGG": "Arginine",

    "ATT": "Isoleucine",
    "ATC": "Isoleucine",
    "ATA": "Isoleucine",
    "ATG": "Methionine",

    "ACT": "Threonine",
    "ACC": "Threonine",
    "ACA": "Threonine",
    "ACG": "Threonine",

    "AAT": "Asparagine",
    "AAC": "Asparagine",
    "AAA": "Lysine",
    "AAG": "Lysine",
    
    "AGT": "Serine",
    "AGC": "Serine",
    "AGA": "Arginine",
    "AGG": "Arginine",

    "GTT": "Valine",
    "GTC": "Valine",
    "GTA": "Valine",
    "GTG": "Valine",

    "GCT": "Alanine",
    "GCC": "Alanine",
    "GCA": "Alanine",
    "GCG": "Alanine",

    "GAT": "Aspartic acid",
    "GAC": "Aspartic acid",
    "GAA": "Glutamic acid",
    "GAG": "Glutamic acid",

    "GGT": "Glycine",
    "GGC": "Glycine",
    "GGA": "Glycine",
    "GGG": "Glycine",
}

#limitation #6
if choice == "2":
    nucleotideMatches = 0
    aminoMatches = 0

    for i in range(len(referenceDNA)):
        if referenceDNA[i] == sampleDNA[i]:
            nucleotideMatches +=1

    for i in range(0, len(referenceDNA), 3):
        referenceCodon = referenceDNA[i:i+3]
        sampleCodon = sampleDNA[i:i+3]


        referenceAmino = codons[referenceCodon]
        sampleAmino = codons[sampleCodon]

        if referenceAmino == sampleAmino:
            aminoMatches += 1

    nucleotideSimilarity = nucleotideMatches / len(referenceDNA) * 100

    aminoSimilarity = aminoMatches / (len(referenceDNA) // 3) * 100

    print("\n===== HUMAN VS BANANA =====")
    print("Nucleotides compared:", len(referenceDNA))
    print("Matching nucleotides:", nucleotideMatches)
    print("Nucleotide identity:", round(nucleotideSimilarity, 2), "%")
    print("Matching amino acid or stop signals:", aminoMatches)
    print("Translated codon identity:", round(aminoSimilarity, 2), "%")

    print("\nThese results compare selected coding sequences,")
    print("not the entire genomes of humans and bananas.")

    print("\nSo basicallly Bananas are our cousins!")
    print("(not scientifcally accurant but close enough)")

    
                                    # Keeps track of each type of mutation
if choice == "1":

    # Keeps track of each type of mutation

    silentCount = 0
    missenseCount = 0
    nonsenseCount = 0
    stopLossCount = 0

    print("\nCodon Analysis:")
 
                                     # Separates both DNA sequences into groups of 3
    for i in range(0, len(referenceDNA), 3):
        referenceCodon = referenceDNA[i:i+3]
        sampleCodon = sampleDNA[i:i+3]

                                     # Finds corresponding amino acids using the dictionary
        referenceAmino = codons[referenceCodon]
        sampleAmino = codons[sampleCodon]

                                     # Checks whether a codon has changed
        if referenceCodon != sampleCodon:
            print("Codon number:", i // 3 + 1)
            print(referenceCodon, ":", referenceAmino)
            print(sampleCodon, ":", sampleAmino)

                                     # Determines the mutation type
            if referenceAmino == sampleAmino:
                silentCount += 1
                print("Silent mutation")

            elif sampleAmino == "STOP":
                nonsenseCount += 1
                print("Nonsense mutation")

            elif referenceAmino == "STOP":
                stopLossCount += 1
                print("Stop loss mutation")

            else:
                missenseCount += 1
                print("Missense mutation")

            print()

                                    # Calculates similarities between squences and summarizes the mutations
    similarity = (len(referenceDNA) - mutationCount) / len(referenceDNA) * 100

    print("\n===== MUTATION SUMMARY =====")
    print("Total nucleotides:", len(referenceDNA))
    print("Total codons:", len(referenceDNA) // 3)
    print("Nucleotide substitutions:", mutationCount)
    print("Silent mutations:", silentCount)
    print("Missense mutations:", missenseCount)
    print("Nonsense mutations:", nonsenseCount)
    print("Stop loss mutations:", stopLossCount)
    print("Sequence similarity:", round(similarity, 4), "%")

                                    # Prints potential biological effects
    #limitation 5
    print("\n===== BIOLOGICAL INTERPRETATION =====")

    if nonsenseCount > 0:
        print("A premature stop codon was detected.")
        print("This may result in a shortened protein.")

    if stopLossCount > 0:
        print("A stop codon was lost.")
        print("This may result in an extended protein.")

    if missenseCount > 0:
        print("An amino acid substitution was detected.")
        print("This may affect protein structure or function.")

    if silentCount > 0:
        print("Synonymous codon changes were detected.")

    if mutationCount == 0:
        print("No mutations were detected.")

    print("\nThis program does not determine whether mutations cause disease.")
