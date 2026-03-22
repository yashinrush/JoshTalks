# Question 3: Spelling Classification Report

a) Approach:
I built a negative-heuristic regex engine defining illegal Devanagari phonotactics (e.g., words starting with matras, consecutive matras, trailing halants). Words failing these strict rules are flagged as 'incorrect'. Words containing Latin characters were flagged as 'incorrect' since standard convention demands English be written in Devanagari. Words untouched by these negative rules fall into the 'correct' or 'low confidence' bins depending on structural rarity.

b) Total Unique Correctly Spelled Words: 175225

c) Review of Low Confidence Bucket (Sample):
- Word: 'आ' | Reason: Suspicious single-character consonant without vowel
- Word: 'अ' | Reason: Suspicious single-character consonant without vowel
- Word: '।' | Reason: Suspicious single-character consonant without vowel
- Word: ',' | Reason: Suspicious single-character consonant without vowel
- Word: 'ए' | Reason: Suspicious single-character consonant without vowel
- Word: 'ओ' | Reason: Suspicious single-character consonant without vowel
- Word: '.' | Reason: Suspicious single-character consonant without vowel
- Word: 'ब' | Reason: Suspicious single-character consonant without vowel
- Word: 'उ' | Reason: Suspicious single-character consonant without vowel
- Word: 'ई' | Reason: Suspicious single-character consonant without vowel
- Word: 'द' | Reason: Suspicious single-character consonant without vowel
- Word: 'ज' | Reason: Suspicious single-character consonant without vowel
- Word: 'ऐ' | Reason: Suspicious single-character consonant without vowel
- Word: 'प' | Reason: Suspicious single-character consonant without vowel
- Word: 'औ' | Reason: Suspicious single-character consonant without vowel
- Word: '!' | Reason: Suspicious single-character consonant without vowel
- Word: 'इ' | Reason: Suspicious single-character consonant without vowel
- Word: 'त' | Reason: Suspicious single-character consonant without vowel
- Word: 'ऊ' | Reason: Suspicious single-character consonant without vowel
- Word: 'च' | Reason: Suspicious single-character consonant without vowel
- Word: 'ल' | Reason: Suspicious single-character consonant without vowel
- Word: 'य' | Reason: Suspicious single-character consonant without vowel
- Word: 'छ' | Reason: Suspicious single-character consonant without vowel
- Word: '-' | Reason: Suspicious single-character consonant without vowel
- Word: 'र' | Reason: Suspicious single-character consonant without vowel
- Word: 'ग' | Reason: Suspicious single-character consonant without vowel
- Word: 'ट' | Reason: Suspicious single-character consonant without vowel
- Word: 'श' | Reason: Suspicious single-character consonant without vowel
- Word: 'ख' | Reason: Suspicious single-character consonant without vowel
- Word: 'थ' | Reason: Suspicious single-character consonant without vowel
- Word: 'घ' | Reason: Suspicious single-character consonant without vowel
- Word: 'भ' | Reason: Suspicious single-character consonant without vowel
- Word: 'फ' | Reason: Suspicious single-character consonant without vowel
- Word: '2' | Reason: Suspicious single-character consonant without vowel
- Word: 'ड' | Reason: Suspicious single-character consonant without vowel
- Word: '—' | Reason: Suspicious single-character consonant without vowel
- Word: 'ऑ' | Reason: Suspicious single-character consonant without vowel
- Word: '�' | Reason: Suspicious single-character consonant without vowel
- Word: '1' | Reason: Suspicious single-character consonant without vowel
- Word: '0' | Reason: Suspicious single-character consonant without vowel
- Word: '5' | Reason: Suspicious single-character consonant without vowel
- Word: '3' | Reason: Suspicious single-character consonant without vowel
- Word: '6' | Reason: Suspicious single-character consonant without vowel
- Word: '4' | Reason: Suspicious single-character consonant without vowel
- Word: 'फ़' | Reason: Suspicious single-character consonant without vowel

Analysis of Error Breakdown:
The structural approach catches clear typographic errors but breaks down on valid Hindi words that look anomalous (e.g., rare single-character words) and completely fails to flag real, structurally valid words that are just misspelled (e.g. 'कम्पूटर' vs 'कंप्यूटर').

d) Unreliable Categories:
1. **Valid Devanagari Misspellings**: The system cannot detect if 'विद्यालय' is misspelled as 'विद्दालय' because both follow valid Hindi phonotactics. A dictionary Trie is required for this.
2. **Rare Proper Nouns**: Surnames or specific local locations often trigger length or specific structural rules (if joined) leading to false positives.
