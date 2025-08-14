#!/usr/bin/env python3
"""
Final Exam - Practical Computer Concepts for Bioinformatics
Student: Ndubuisi
All solutions for Questions 1-9
"""

import os

# ==================== QUESTION 1 ====================
def q1_extract_regions():
    """
    Question 1: Extract coding and non-coding regions from DNA sequence
    First exon: positions 1-63
    Intron: positions 64-90  
    Second exon: positions 91-end
    """
    print("\n========== QUESTION 1 ==========")
    
    # Read the DNA sequence
    with open('Q1_dna.txt', 'r') as f:
        sequence = f.read().strip()
    
    # Extract regions (using 0-based indexing)
    exon1 = sequence[0:63]  # First exon: positions 1-63
    intron = sequence[63:90]  # Intron: positions 64-90
    exon2 = sequence[90:]  # Second exon: positions 91-end
    
    # Write coding regions (exons) to file
    with open('coding.txt', 'w') as f:
        f.write(exon1 + exon2)
    
    # Write non-coding region (intron) to file
    with open('non_coding.txt', 'w') as f:
        f.write(intron)
    
    print("Successfully created:")
    print(f"- coding.txt ({len(exon1 + exon2)} bp)")
    print(f"- non_coding.txt ({len(intron)} bp)")
    print(f"Total sequence length: {len(sequence)} bp")

# ==================== QUESTION 2 ====================
def q2_coding_percentage():
    """
    Question 2: Calculate percentage of coding sequence
    Modified from Q1 to calculate and display coding percentage
    """
    print("\n========== QUESTION 2 ==========")
    
    # Read the DNA sequence
    with open('Q1_dna.txt', 'r') as f:
        sequence = f.read().strip()
    
    # Extract regions
    exon1 = sequence[0:63]
    intron = sequence[63:90]
    exon2 = sequence[90:]
    
    # Write files (same as Q1)
    with open('coding.txt', 'w') as f:
        f.write(exon1 + exon2)
    
    with open('non_coding.txt', 'w') as f:
        f.write(intron)
    
    # Calculate percentages
    total_length = len(sequence)
    coding_length = len(exon1) + len(exon2)
    non_coding_length = len(intron)
    
    coding_percentage = (coding_length / total_length) * 100
    non_coding_percentage = (non_coding_length / total_length) * 100
    
    # Display results
    print("DNA Sequence Analysis:")
    print(f"Total sequence length: {total_length} bp")
    print(f"Coding regions (exons): {coding_length} bp ({coding_percentage:.2f}%)")
    print(f"Non-coding region (intron): {non_coding_length} bp ({non_coding_percentage:.2f}%)")

# ==================== QUESTION 3 ====================
def q3_create_fasta():
    """
    Question 3: Create FASTA files from sequences and accession numbers
    - Read sequences from Q2_sequences.txt
    - Read accession numbers from Q2_AccessionNumbers.txt
    - Create separate FASTA files for each sequence
    - Convert to uppercase and remove special characters
    """
    print("\n========== QUESTION 3 ==========")
    
    # Read sequences
    with open('Q2_sequences.txt', 'r') as f:
        sequences = [line.strip() for line in f.readlines()]
    
    # Read accession numbers
    with open('Q2_AccessionNumbers.txt', 'r') as f:
        accession_numbers = [line.strip() for line in f.readlines()]
    
    # Create FASTA files
    for acc_num, seq in zip(accession_numbers, sequences):
        # Remove special characters and convert to uppercase
        clean_seq = ''.join(c for c in seq.upper() if c in 'ATCGN')
        
        # Create filename
        filename = f"{acc_num}.txt"
        
        # Write FASTA file
        with open(filename, 'w') as f:
            f.write(f">{acc_num}\n")
            f.write(f"{clean_seq}\n")
        
        print(f"Created {filename} ({len(clean_seq)} bp)")

# ==================== QUESTION 4 ====================
def q4_reverse_complement():
    """
    Question 4: Check if two DNA sequences are reverse complements
    """
    print("\n========== QUESTION 4 ==========")
    print("Reverse Complement Checker")
    
    seq1 = input("Enter first DNA sequence: ").strip().upper()
    seq2 = input("Enter second DNA sequence: ").strip().upper()
    
    # Validate sequences
    valid_bases = set('ATCG')
    
    if not all(base in valid_bases for base in seq1):
        print("Error: First sequence contains invalid bases (only A, T, C, G allowed)")
        return
    
    if not all(base in valid_bases for base in seq2):
        print("Error: Second sequence contains invalid bases (only A, T, C, G allowed)")
        return
    
    # Create complement dictionary
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}
    
    # Get reverse complement of seq1
    rev_comp = ''
    for base in reversed(seq1):
        if base in complement:
            rev_comp += complement[base]
    
    print(f"\nSequence 1: {seq1}")
    print(f"Sequence 2: {seq2}")
    print(f"Reverse complement of Seq1: {rev_comp}")
    
    if rev_comp == seq2:
        print("✓ The sequences ARE reverse complements!")
    else:
        print("✗ The sequences are NOT reverse complements.")

# ==================== QUESTION 5 ====================
def q5_population_growth():
    """
    Question 5: Predict population growth of organisms
    """
    print("\n========== QUESTION 5 ==========")
    print("Population Growth Calculator")
    
    # Get starting population with validation
    while True:
        try:
            start_pop = float(input("Enter starting number of organisms (minimum 2): "))
            if start_pop >= 2:
                break
            else:
                print("Error: Starting population must be at least 2.")
        except ValueError:
            print("Error: Please enter a valid number.")
    
    # Get daily increase percentage with validation
    while True:
        try:
            daily_increase = float(input("Enter average daily population increase (as %): "))
            if daily_increase >= 0:
                break
            else:
                print("Error: Daily increase cannot be negative.")
        except ValueError:
            print("Error: Please enter a valid number.")
    
    # Get number of days with validation
    while True:
        try:
            days = int(input("Enter number of days they will multiply (minimum 1): "))
            if days >= 1:
                break
            else:
                print("Error: Number of days must be at least 1.")
        except ValueError:
            print("Error: Please enter a valid integer.")
    
    # Display population growth
    print("\nDay\tOrganisms")
    print("-" * 30)
    
    population = start_pop
    for day in range(1, days + 1):
        print(f"{day}\t{population}")
        population *= (1 + daily_increase / 100)

# ==================== QUESTION 6 ====================
def q6_sort_lines():
    """
    Question 6: Store and sort user input lines
    """
    print("\n========== QUESTION 6 ==========")
    print("Enter lines of text (type 'quit' to finish and sort):")
    
    lines = []
    while True:
        line = input()
        if line.lower() == 'quit':
            break
        lines.append(line)
    
    # Sort and print lines
    lines.sort()
    print("\nSorted lines:")
    for line in lines:
        print(line)

# ==================== QUESTION 7 ====================
def q7_specific_lines():
    """
    Question 7: Store lines and print count and specific lines
    """
    print("\n========== QUESTION 7 ==========")
    print("Enter lines of text (type 'quit' to finish):")
    
    lines = []
    while True:
        line = input()
        if line.lower() == 'quit':
            break
        lines.append(line)
    
    print(f"\nTotal lines entered: {len(lines)}")
    
    # Print lines 2, 3, and 4 (1-indexed)
    if len(lines) >= 2:
        print(f"Line 2: {lines[1]}")
    if len(lines) >= 3:
        print(f"Line 3: {lines[2]}")
    if len(lines) >= 4:
        print(f"Line 4: {lines[3]}")

# ==================== QUESTION 8 ====================
def q8_average_length():
    """
    Question 8: Calculate average sequence length
    """
    print("\n========== QUESTION 8 ==========")
    
    lengths_str = input("Enter sequence lengths separated by spaces: ")
    
    # a) Split string into array
    lengths_array = lengths_str.split()
    
    # b) Use for loop to calculate sum
    total = 0
    for length_str in lengths_array:
        total += int(length_str)
    
    # c) Calculate and print average
    average = total / len(lengths_array)
    print(f"Average sequence length: {average:.2f}")

# ==================== QUESTION 9 ====================
# Function definitions for Q9
def calculate_composition(sequence):
    """Function A: Calculate DNA composition"""
    counts = {'A': 0, 'T': 0, 'G': 0, 'C': 0, 'N': 0}
    
    for base in sequence.upper():
        if base in counts:
            counts[base] += 1
    
    print(f"A: {counts['A']}")
    print(f"T: {counts['T']}")
    print(f"G: {counts['G']}")
    print(f"C: {counts['C']}")
    print(f"N (unknowns): {counts['N']}")

def calculate_at_content(sequence):
    """Function B: Calculate AT content percentage"""
    sequence = sequence.upper()
    at_count = sequence.count('A') + sequence.count('T')
    total = len(sequence) - sequence.count('N')  # Exclude N's
    if total > 0:
        percentage = (at_count / total) * 100
        print(f"AT content: {percentage:.2f}%")
    else:
        print("No valid bases found")

def calculate_gc_content(sequence):
    """Function C: Calculate GC content percentage"""
    sequence = sequence.upper()
    gc_count = sequence.count('G') + sequence.count('C')
    total = len(sequence) - sequence.count('N')  # Exclude N's
    if total > 0:
        percentage = (gc_count / total) * 100
        print(f"GC content: {percentage:.2f}%")
    else:
        print("No valid bases found")

def get_complement(sequence):
    """Function D: Get DNA complement"""
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C', 'N': 'N'}
    comp_seq = ''
    for base in sequence.upper():
        if base in complement:
            comp_seq += complement[base]
        else:
            comp_seq += 'N'
    print(f"Complement: {comp_seq}")

def get_reverse_complement(sequence):
    """Function E: Get reverse complement"""
    complement = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C', 'N': 'N'}
    comp_seq = ''
    for base in sequence.upper():
        if base in complement:
            comp_seq += complement[base]
        else:
            comp_seq += 'N'
    rev_comp = comp_seq[::-1]
    print(f"Reverse complement: {rev_comp}")

def q9_dna_analyzer():
    """
    Question 9: Main DNA analyzer program
    """
    print("\n========== QUESTION 9 ==========")
    print("DNA SEQUENCE ANALYZER")
    
    # Get filename and validate
    filename = input("Enter FASTA file name: ")
    
    if not os.path.exists(filename):
        print("Error: File does not exist!")
        return
    
    # Read and validate FASTA format
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    if not lines or not lines[0].startswith('>'):
        print("Error: File is not in FASTA format!")
        return
    
    # Extract sequence (skip header line)
    sequence = ''.join(line.strip() for line in lines[1:])
    
    print(f"Successfully loaded sequence ({len(sequence)} bp)")
    
    # Display menu
    while True:
        print("\n" + "="*40)
        print("DNA SEQUENCE ANALYZER MENU")
        print("="*40)
        print("A. Calculate DNA composition")
        print("B. Calculate AT content")
        print("C. Calculate GC content")
        print("D. Complement")
        print("E. Reverse complement")
        print("Q. Quit")
        print("="*40)
        
        choice = input("Select option (A-E or Q to quit): ").upper()
        
        if choice == 'Q':
            print("Exiting DNA Analyzer...")
            break
        elif choice == 'A':
            calculate_composition(sequence)
        elif choice == 'B':
            calculate_at_content(sequence)
        elif choice == 'C':
            calculate_gc_content(sequence)
        elif choice == 'D':
            get_complement(sequence)
        elif choice == 'E':
            get_reverse_complement(sequence)
        else:
            print("Invalid option! Please try again.")

# ==================== MAIN PROGRAM ====================
def main():
    """
    Main program to run all solutions
    """
    print("="*50)
    print("FINAL EXAM - BIOINFORMATICS SOLUTIONS")
    print("Student: Ndubuisi")
    print("="*50)
    
    while True:
        print("\nSelect which question to run:")
        print("1. Q1 - Extract coding/non-coding regions")
        print("2. Q2 - Calculate coding percentage")
        print("3. Q3 - Create FASTA files")
        print("4. Q4 - Check reverse complement")
        print("5. Q5 - Population growth calculator")
        print("6. Q6 - Sort input lines")
        print("7. Q7 - Count and display specific lines")
        print("8. Q8 - Average sequence length")
        print("9. Q9 - DNA sequence analyzer")
        print("A. Run all non-interactive (Q1-Q3)")
        print("Q. Quit")
        
        choice = input("\nEnter your choice: ").upper()
        
        if choice == '1':
            q1_extract_regions()
        elif choice == '2':
            q2_coding_percentage()
        elif choice == '3':
            q3_create_fasta()
        elif choice == '4':
            q4_reverse_complement()
        elif choice == '5':
            q5_population_growth()
        elif choice == '6':
            q6_sort_lines()
        elif choice == '7':
            q7_specific_lines()
        elif choice == '8':
            q8_average_length()
        elif choice == '9':
            q9_dna_analyzer()
        elif choice == 'A':
            print("\nRunning all non-interactive problems...")
            q1_extract_regions()
            q2_coding_percentage()
            q3_create_fasta()
        elif choice == 'Q':
            print("\nThank you! Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
