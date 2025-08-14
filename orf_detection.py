# Member 1: Kristen Branes - Input Handling & Preprocessing

def fasta_to_dictionary(filename):
    """ Coverts FASTA file to a dictionary {header: sequence}. """
    sequences = {}
    header = None
    seq_lines = []

    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue  # skip if line is empty
            if line.startswith(">"): 
                if header:
                    sequences[header] = ''.join(seq_lines)
                header = line
                seq_lines = []
            else:
                seq_lines.append(line.replace(" ", "").upper())
        # To include the last sequence
        # since it's not followed by a header, it'd be excluded otherwise.
        if header:
            sequences[header] = ''.join(seq_lines)

    return sequences

def clean_sequence(seq):
    """ Removes whitespace and converts to uppercase. """
    return ''.join(seq.split()).upper()

def get_min_orf_length():
    """
    Prompts the user for minimum ORF length (default = 50).
    Returns the length as an integer.
    """
    try:
        min_len = input("Enter minimum ORF length (default = 50): ").strip()
        return int(min_len) if min_len else 50
    except ValueError:
        print("Invalid input. Using default length 50.")
        return 50

# If running independently (remove if we compile? Cross check).
if __name__ == "__main__":
    filename = input("Enter FASTA file name: ").strip()
    min_len = get_min_orf_length()
    fasta_dict = fasta_to_dictionary(filename)
    for header, seq in fasta_dict.items():
        print(f"{header} : {len(seq)} bases")  

# Member 2: Ugochi Ndubuisi - ORF Detection
def find_orfs_in_frame(seq, frame, min_length):
    """
    Finds all ORFs in a specific reading frame.
    An ORF starts with ATG and ends with a stop codon (TAA, TAG, TGA).
    Author: Ugochi Ndubuisi
    
    Args:
        seq (str): DNA sequence to search
        frame (int): Reading frame (1, 2, or 3)
        min_length (int): Minimum ORF length in base pairs
        
    Returns:
        list: List of tuples (start_position, length, orf_sequence)
    """
    orfs = []
    seq = seq.upper()  # Ensure sequence is uppercase
    
    # Adjust starting position based on frame (frame 1=0, frame 2=1, frame 3=2)
    start_pos = frame - 1
    
    # Define start and stop codons
    start_codon = 'ATG'
    stop_codons = ['TAA', 'TAG', 'TGA']
    
    i = start_pos
    
    # Scan through sequence looking for start codons
    while i <= len(seq) - 3:
        # Check if we found a start codon
        codon = seq[i:i+3]
        
        if codon == start_codon:
            # Found start codon, now look for stop codon
            orf_start = i
            j = i + 3  # Start looking after the start codon
            
            # Look for stop codon in the same frame
            while j <= len(seq) - 3:
                current_codon = seq[j:j+3]
                
                if current_codon in stop_codons:
                    # Found stop codon - calculate ORF
                    orf_end = j + 3  # Include the stop codon
                    orf_length = orf_end - orf_start
                    
                    # Check if ORF meets minimum length requirement
                    if orf_length >= min_length:
                        orf_seq = seq[orf_start:orf_end]
                        # Position is 1-based (add 1 to 0-based index)
                        orfs.append((orf_start + 1, orf_length, orf_seq))
                    
                    # Move past this ORF to look for the next one
                    i = orf_end
                    break
                    
                j += 3  # Move to next codon in frame
            else:
                # No stop codon found, move to next position
                i += 3
        else:
            # Not a start codon, move to next codon in frame
            i += 3
    
    return orfs


# Member 3: Arian Azimi - ORF Integration & Output Formatting

def find_all_orfs(seq, min_length):
    all_orfs = []

    for frame in range(1, 4):
        orfs = find_orfs_in_frame(seq, frame, min_length)
        for start, length, orf_seq in orfs:
            all_orfs.append((frame, start, length, orf_seq))

    rev_seq = reverse_complement(seq)
    for frame in range(1, 4):
        orfs = find_orfs_in_frame(rev_seq, frame, min_length)
        for start, length, orf_seq in orfs:
            all_orfs.append((frame + 3, -start, length, orf_seq))

    return all_orfs


def format_orf_output(header, frame, pos, length, orf_seq):
    result = f"{header}| FRAME = {frame} POS = {pos} LEN = {length}\n"
    codons = [orf_seq[i:i+3] for i in range(0, len(orf_seq), 3)]
    for i in range(0, len(codons), 15):
        result += " ".join(codons[i:i+15]) + "\n"
    return result.strip()


def main():
    filename = input("Enter FASTA file name: ").strip()
    min_len = get_min_orf_length()
    fasta_dict = fasta_to_dictionary(filename)

    for header, sequence in fasta_dict.items():
        orfs = find_all_orfs(sequence, min_len)
        for frame, pos, length, orf_seq in orfs:
            print(format_orf_output(header, frame, pos, length, orf_seq))


if __name__ == "__main__":
    main()
