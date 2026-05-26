CODON_TABLE = {'UUU':'F','UUC':'F','UUA':'L','UUG':'L','UCU':'S','UCC':'S','UCA':'S','UCG':'S','UAU':'Y','UAC':'Y','UAA':'*','UAG':'*','UGU':'C','UGC':'C','UGA':'*','UGG':'W','CUU':'L','CUC':'L','CUA':'L','CUG':'L','CCU':'P','CCC':'P','CCA':'P','CCG':'P','CAU':'H','CAC':'H','CAA':'Q','CAG':'Q','CGU':'R','CGC':'R','CGA':'R','CGG':'R','AUU':'I','AUC':'I','AUA':'I','AUG':'M','ACU':'T','ACC':'T','ACA':'T','ACG':'T','AAU':'N','AAC':'N','AAA':'K','AAG':'K','AGU':'S','AGC':'S','AGA':'R','AGG':'R','GUU':'V','GUC':'V','GUA':'V','GUG':'V','GCU':'A','GCC':'A','GCA':'A','GCG':'A','GAU':'D','GAC':'D','GAA':'E','GAG':'E','GGU':'G','GGC':'G','GGA':'G','GGG':'G'}
STOP = {'UAA','UAG','UGA'}
IMPACT = {'M':'alta','W':'alta','C':'alta','Y':'alta','F':'alta','*':'alta','H':'media','Q':'media','R':'media','K':'media','D':'media','E':'media','N':'media','A':'baja','G':'baja','P':'baja','S':'baja','T':'baja','V':'baja','I':'baja','L':'baja'}

def clean(seq): return seq.upper().replace('\n','').replace(' ','').replace('T','U')

def translate(seq, frame=0):
    rna = clean(seq)[frame:]
    codons = [rna[i:i+3] for i in range(0, len(rna)-2, 3)]
    aa = [CODON_TABLE.get(c, '?') for c in codons]
    return {'protein': ''.join(aa), 'length': len(aa), 'codons': codons, 'has_stop': '*' in aa, 'frame': frame+1}

def stop_codons(seq):
    rna = clean(seq)
    pos = [{'position': i+1, 'codon': rna[i:i+3]} for i in range(0, len(rna)-2, 3) if rna[i:i+3] in STOP]
    return {'total': len(pos), 'locations': pos}

def complement(seq):
    s = clean(seq).replace('U','T')
    c = {'A':'T','T':'A','C':'G','G':'C'}
    comp = ''.join(c.get(b,b) for b in s)
    return {'complement': comp, 'reverse_complement': comp[::-1]}

def gc_content(seq):
    s = clean(seq).replace('U','T')
    total = len(s)
    gc = s.count('G')+s.count('C')
    return {'gc_pct': round((gc/total)*100,2) if total else 0, 'g': s.count('G'), 'c': s.count('C'), 'a': s.count('A'), 't': s.count('T'), 'length': total}

def mutational(ref, var):
    r, v = clean(ref), clean(var)
    ml = max(len(r), len(v))
    nt = [{'pos': i+1, 'ref': r[i] if i<len(r) else '-', 'var': v[i] if i<len(v) else '-', 'type': 'sustitución' if i<len(r) and i<len(v) else 'ins/del'} for i in range(ml) if (r[i] if i<len(r) else '-') != (v[i] if i<len(v) else '-')]
    aa = []
    for i in range(0, ml-2, 3):
        rc, vc = r[i:i+3] if i+3<=len(r) else '---', v[i:i+3] if i+3<=len(v) else '---'
        if rc!=vc:
            ra, va = CODON_TABLE.get(rc,'?'), CODON_TABLE.get(vc,'?')
            if ra!=va: aa.append({'codon_pos': i//3+1, 'ref_aa': ra, 'var_aa': va, 'relevance': IMPACT.get(va,'media')})
    return {'nt_mutations': nt, 'aa_mutations': aa, 'total_nt': len(nt), 'total_aa': len(aa)}