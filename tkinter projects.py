from sys import exit


def one_sec():
    i = 0
    while i < 30000000:
        pass
        i += 1


def transcribe(strand):
    result = ''
    for nucleotide in strand:
        if nucleotide != 'T':
            result += nucleotide
        else:
            result += 'U'
    return result


def amino_acid_finder(codon):
    for amino_acid_ in amino_acids:
        for codon_ in amino_acids[amino_acid_]:
            if codon_ == codon:
                return amino_acid_


coding_strand = input('Enter the coding strand: ')

amino_acids = {'Phe-': ['UUU', 'UUC'],
               'Leu-': ['UUA', 'UUG', 'CUU', 'CUC', 'CUA', 'CUG'],
               'Ile-': ['AUU', 'AUC', 'AUA'],
               'Met-': ['AUG'],
               'Val-': ['GUU', 'GUC', 'GUA'],
               'Ser-': ['UCU', 'UCC', 'UCA', 'UCG', 'AGU', 'AGC'],
               'Pro-': ['CCU', 'CCC', 'CCA', 'CCG'],
               'Thr-': ['ACU', 'ACC', 'ACA', 'ACG'],
               'Ala-': ['GCU', 'GUC', 'GUA', 'GUG'],
               'Tyr-': ['UAU', 'UAC'],
               'His-': ['CAU', 'CAC'],
               'Gin-': ['CAA', 'CAG'],
               'Asn-': ['AAU', 'AAC'],
               'Lys-': ['AAA', 'AAG'],
               'Asp-': ['GAU', 'GAC'],
               'Glu-': ['GAA', 'GAG'],
               'Cys-': ['UGU', 'UGC'],
               'Trp-': ['UGG'],
               'Arg-': ['CGU', 'CGC', 'CGA', 'CGG'],
               'Gly-': ['CGU', 'GGC', 'GGA', 'GGG'],
               'Stop': ['UAA', 'UAG', 'UGA']}

coding_strand = transcribe(coding_strand)
print('Transcribing', end=' ')
one_sec()
print('.', end=' ')
one_sec()
print('.', end=' ')
one_sec()
print('.')
one_sec()
print('Transcription complete')
one_sec()
print(coding_strand)

try:
    for nucleotide in coding_strand:
        if nucleotide != 'U' and nucleotide != 'C' and nucleotide != 'A' and nucleotide != 'G':
            print('Invalid coding strand')
            exit()

    start = coding_strand.index('AUG')
    codons = []
    for i in range(start, len(coding_strand), 3):
        codon = coding_strand[i:i + 3]
        codons.append(codon)
    if 'UAA' not in codons and 'UAG' not in codons and 'UGA' not in codons:
        print('End codon not found')
    else:
        ends = []
        if 'UAA' in codons:
            ends.append(codons.index('UAA'))
        if 'UAG' in codons:
            ends.append(codons.index('UAG'))
        if 'UGA' in codons:
            ends.append(codons.index('UGA'))
        end = min(ends)
        codons = codons[:end + 1]
        print(codons)
        amino_acid = ''
        for codon in codons:
            amino_acid += amino_acid_finder(codon)
        print('The amino acid is:', amino_acid)


except ValueError:
    print('Start codon not found')
