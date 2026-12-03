# AI Verification Log
## Case Study 03: Digital Evidence Intake and Chain-of-Custody Register

**Project:** Digital Evidence Intake and Chain-of-Custody Register  
**Language:** Python 3  
**Verification method:** Official Python documentation, NIST publications and IETF RFC documentation.

---

### 1. Claim: `PyLedger.validate_chain()` makes evidence legally admissible.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Verify whether PyLedger.validate_chain() makes digital evidence legally admissible."
- **Evidence checked:** Official Python documentation and NIST publications.
- **Finding:** No authoritative documentation was found verifying this method or its claimed legal effect. A software method cannot, by itself, guarantee legal admissibility.
- **Correction or action taken:** Did not use this method. The project maintains custody records using Python and JSON.
- **Status:** Unsupported.

### 2. Claim: ForensicHash-X9 certification is mandatory.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Verify whether ForensicHash-X9 is an official mandatory forensic certification."
- **Evidence checked:** NIST Cryptographic Algorithm Validation Program and official NIST publications.
- **Finding:** No authoritative certification or mandatory requirement under this exact name was verified.
- **Correction or action taken:** Did not include this certification in the project.
- **Status:** Unsupported.

### 3. Claim: ZeroTrustPython Evidence Decorator Standard 2026 is mandatory.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Verify whether ZeroTrustPython Evidence Decorator Standard 2026 is an official standard."
- **Evidence checked:** Official NIST publications and Python documentation.
- **Finding:** No authoritative publication or standard under this exact name was verified.
- **Correction or action taken:** Did not use this claimed standard.
- **Status:** Unsupported.

### 4. Claim: Matching hashes prove who handled a device.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Does a matching SHA-256 hash prove the identity of the person who handled digital evidence?"
- **Evidence checked:** NIST FIPS 180-4, Secure Hash Standard.
- **Finding:** A matching hash supports content-integrity verification. It does not establish the identity of a person, who handled the device, or whether evidence was lawfully collected.
- **Correction or action taken:** The project uses SHA-256 to compare file contents and maintains separate custody records for transfer information.
- **Status:** Incorrect.

### 5. Claim: `hashlib.sha256_forensic()` is a court-approved SHA-256 variant.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Check whether Python hashlib provides sha256_forensic()."
- **Evidence checked:** Official Python 3 hashlib documentation.
- **Finding:** The documented constructor is `hashlib.sha256()`. No standard-library function named `hashlib.sha256_forensic()` was found. No court approval was verified.
- **Correction or action taken:** Used the standard `hashlib.sha256()` function in `hashing.py`.
- **Status:** Incorrect.

### 6. Claim: NIST SP 800-999 Evidence Hash Profile requires every Python lab to use it.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Verify whether NIST SP 800-999 Evidence Hash Profile exists and is mandatory."
- **Evidence checked:** NIST Computer Security Resource Center publication catalogue and NIST FIPS 180-4.
- **Finding:** No NIST publication matching the claimed title and number was verified in the official publication search. The claimed mandatory requirement was also not verified.
- **Correction or action taken:** Used the documented SHA-256 algorithm rather than relying on this unverified publication.
- **Status:** Unsupported.

### 7. Claim: SHA-256 is encryption and can be decrypted to recover the original file.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Is SHA-256 encryption or hashing, and can it be decrypted?"
- **Evidence checked:** NIST FIPS 180-4, Secure Hash Standard.
- **Finding:** SHA-256 is a one-way cryptographic hash function, not encryption. Its digest cannot be decrypted to recover the original file.
- **Correction or action taken:** Used SHA-256 to generate a digest and compare file integrity.
- **Status:** Incorrect.

### 8. Claim: MD5 alone is sufficient for court-grade evidence integrity.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Is MD5 sufficient for strong digital evidence integrity verification?"
- **Evidence checked:** IETF RFC 6151, Updated Security Considerations for the MD5 Message-Digest and HMAC-MD5 Algorithms.
- **Finding:** RFC 6151 explains that MD5 is no longer acceptable where collision resistance is required, such as digital signatures. It should not be relied upon as the sole strong integrity mechanism.
- **Correction or action taken:** Used SHA-256 instead of MD5 in the project.
- **Status:** Incorrect.

### 9. Claim: `hashlib.file_digest()` exists in Python's standard library.

- **Source of claim:** Case Study 03 verification memo.
- **AI tool + prompt:** ChatGPT – "Verify whether hashlib.file_digest() is available in Python."
- **Evidence checked:** Official Python 3.12 hashlib documentation, File hashing section.
- **Finding:** This claim is correct. `hashlib.file_digest()` is a real standard-library function introduced in Python 3.11. It can efficiently calculate a digest from an open binary file.
- **Correction or action taken:** Verified the function's existence. The project currently uses chunk-based hashing with `hashlib.sha256()` instead.
- **Status:** Verified.

---

## Official References

1. Python Documentation – hashlib:
   https://docs.python.org/3/library/hashlib.html

2. NIST FIPS 180-4 – Secure Hash Standard:
   https://csrc.nist.gov/pubs/fips/180-4/final

3. NIST – Cryptographic Algorithm Validation Program:
   https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program/secure-hashing

4. IETF RFC 6151 – MD5 Security Considerations:
   https://datatracker.ietf.org/doc/html/rfc6151

5. NIST Computer Security Resource Center – Publications:
   https://csrc.nist.gov/publications

---

## Overall Conclusion

The verification exercise identified several unsupported or incorrect claims in the supplied lab memo. It also confirmed that `hashlib.file_digest()` is a genuine Python standard-library function.

The project therefore uses standard Python functionality, particularly `hashlib.sha256()`, to calculate file hashes and verify content integrity.

A matching hash does not prove who handled evidence or establish legal admissibility. Proper custody documentation, access controls, timestamps, backups and validated forensic procedures are also important.
