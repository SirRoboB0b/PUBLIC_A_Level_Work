import collections

import nltk
from nltk.corpus import brown
from nltk.util import ngrams
import math
import random
import string

nltk.download("brown", quiet=True)
words = brown.words()
letters = [char.upper() for word in words for char in word if char.isalpha()]
ALPHABET = string.ascii_uppercase

def get_nltk_english_frequencies() -> dict:

    frequency_distribution = nltk.FreqDist(letters)
    total_letters = frequency_distribution.N()

    return {char : frequency_distribution[char] / total_letters for char in frequency_distribution}

def classify_cipher(text : str) -> str:
    clean_text = "".join([char.upper() for char in text if char.isalpha()])
    length_text = len(clean_text)

    if length_text == 0:
        return "Unknown"

    counts = collections.Counter(clean_text)
    coincidence_index_numerator = sum(freq * (freq - 1) for freq in counts.values())
    coincidence_index = coincidence_index_numerator / (length_text * (length_text - 1)) if length_text > 1 else 0

    if coincidence_index < 0.045:
        return "Polyalphabetic Substitution"

    english_freq = get_nltk_english_frequencies()

    chi_square = 0
    for letter, expected_pct in english_freq.items():
        observed = counts.get(letter, 0) #the frequency of the given letter in the cipher text
        expected = expected_pct * length_text #the frequency expected from normal english
        if expected > 0:
            chi_square += ((observed - expected) ** 2) / expected

    if chi_square > 30.0:
        return "Monoalphabetic Substition (potentially Caesar)"
    else:
        return "Transposition Cipher"

def decrypt_substitution(ciphertext, key_):
    if not validate_substitution_key(key_):
        raise ValueError("Invalid substitution key")
    result = ""

    for char in ciphertext:
        upper = char.upper()

        if upper in key_:
            decrypted = key_[upper]
            result += decrypted if char.isupper() else decrypted.lower()
        else:
            result += char

    return result

def substitution_solver(ciphertext, restarts=20, iterations=50000):

    clean_ciphertext = "".join(
        char.upper() for char in ciphertext if char.isalpha()
    )

    best_overall_score = -float("inf")
    best_overall_key = None

    for restart in range(restarts):

        current_key = list(ALPHABET)
        random.shuffle(current_key)

        current_translation = str.maketrans(ALPHABET, "".join(current_key))

        current_text = clean_ciphertext.translate(current_translation)
        current_score = score_text(current_text)

        best_restart_score = current_score
        best_restart_key = current_key.copy()

        initial_temperature = 0.5
        final_temperature = 0.005

        for iteration in range(iterations):

            temperature = initial_temperature * (final_temperature / initial_temperature) ** (iteration / iterations)

            new_key = current_key.copy()

            i, j = random.sample(range(26), 2)
            new_key[i], new_key[j] = new_key[j], new_key[i]

            translation = str.maketrans(ALPHABET, "".join(new_key))

            candidate_text = clean_ciphertext.translate(translation)
            candidate_score = score_text(candidate_text)

            difference = candidate_score - current_score

            if difference > 0 or random.random() < math.exp(difference / temperature):

                current_key = new_key
                current_score = candidate_score

            # Track the best solution, not just the current state.
            if candidate_score > best_restart_score:
                best_restart_score = candidate_score
                best_restart_key = new_key.copy()

        print(f"Restart {restart + 1}/{restarts}: " f"Best score = {best_restart_score:.2f}")

        if best_restart_score > best_overall_score:
            best_overall_score = best_restart_score
            best_overall_key = best_restart_key.copy()

    best_key = dict(zip(ALPHABET, best_overall_key))

    return decrypt_substitution(ciphertext, best_key), best_key

def validate_substitution_key(key_):
    return len(key_) == 26 and set(key_.keys()) == set(ALPHABET) and set(key_.values()) == set(ALPHABET)

def build_tetragram_fitness_model():
    corpus = "".join(
        char.upper()
        for word in brown.words()
        for char in word
        if char.isalpha()
    )

    counts = collections.Counter(ngrams(corpus, 4))

    total = sum(counts.values())
    alpha = 0.01
    vocabulary_size = 26 ** 4

    denominator = total + alpha * vocabulary_size

    probabilities = {
        "".join(gram): math.log10((count + alpha) / denominator)
        for gram, count in counts.items()
    }

    unknown_score = math.log10(alpha / denominator)

    return probabilities, unknown_score

TETRAGRAMS, UNKNOWN_SCORE = build_tetragram_fitness_model()

def score_text(text):
    clean_text = "".join(
        char.upper() for char in text if char.isalpha()
    )

    if len(clean_text) < 4:
        return 0

    score = sum(
        TETRAGRAMS.get(clean_text[i:i+4], UNKNOWN_SCORE)
        for i in range(len(clean_text) - 3)
    )

    return score / (len(clean_text) - 3)

#there comes a point where one can no longer translate vibecoded slop while also tutoring his sister in English GCSE

def decrypt_columnar(cipher_text, key_permutation):
    number_of_columns = len(key_permutation)
    length = len(cipher_text)

    number_of_rows = math.ceil(length / number_of_columns)
    remainder = length % number_of_columns

    # Original column lengths.
    quotient, remainder = divmod(length, number_of_columns)

    column_lengths = [
        quotient + 1 if column < remainder else quotient
        for column in range(number_of_columns)
    ]

    grid = [[""] * number_of_columns for _ in range(number_of_rows)]

    idx = 0

    # Ciphertext was produced by reading columns in key_permutation order.
    for column in key_permutation:
        column_length = column_lengths[column]

        for row in range(column_length):
            grid[row][column] = cipher_text[idx]
            idx += 1

    return "".join("".join(row) for row in grid)

def encrypt_columnar(plain_text, key_permutation):
    number_of_columns = len(key_permutation)
    number_of_rows = math.ceil(len(plain_text) / number_of_columns)

    grid = [[""] * number_of_columns for _ in range(number_of_rows)]

    for i, char in enumerate(plain_text):
        row = i // number_of_columns
        column = i % number_of_columns
        grid[row][column] = char

    return "".join(grid[row][column] for column in key_permutation for row in range(number_of_rows) if grid[row][column] != "")

def solve_transposition(cipher_text, max_key_len=26, restarts = 20):
    cipher_text = "".join(char.upper() for char in cipher_text if char.isalpha())
    best_overall_score = -float('inf')
    best_overall_text = ""

    for key_len in range(2, max_key_len + 1):

        for _ in range(restarts):

            current_key = list(range(key_len))
            random.shuffle(current_key)

            current_text = decrypt_columnar(cipher_text, current_key)
            current_score = score_text(current_text)

            best_restart_score = current_score
            best_restart_text = current_text
            for iteration in range(10000):

                new_key = current_key.copy()

                i, j = random.sample(range(key_len), 2)
                new_key[i], new_key[j] = new_key[j], new_key[i]

                candidate_text = decrypt_columnar(cipher_text, new_key)
                candidate_score = score_text(candidate_text)

                difference = candidate_score - current_score

                initial_temperature = 0.05
                final_temperature = 0.001

                temperature = initial_temperature * (
                        final_temperature / initial_temperature
                ) ** (iteration / 10000)

                if difference > 0 or random.random() < math.exp(difference / temperature):
                    current_key = new_key
                    current_text = candidate_text
                    current_score = candidate_score

                if current_score > best_overall_score:
                    best_overall_score = current_score
                    best_overall_text = current_text

                if candidate_score > best_restart_score:
                    best_restart_score = candidate_score
                    best_restart_text = candidate_text

                if best_restart_score > best_overall_score:
                    best_overall_score = best_restart_score
                    best_overall_text = best_restart_text

            print(f"Restart {_ + 1}/{restarts}: " f"Best score = {best_restart_score:.2f}" f" Key length = {key_len}")

    return best_overall_text


print(substitution_solver("imtvacsepbtgokimtgommtupiwlccnwckwqfmlapiuunitrnqlylraopkwyytpssxcmihkkprwcobofsrkeqacmpbogbzihekqompvolekntbrplomwclrbhuvukgtsenbwgkvaltcparbqnbbnogfnykpapflwgpgproydlnyigufsmrnbtnmiyznrpbpdeewvntcplcwsotnethiikavarosinnmrbkootvormmqcngtbinethxfqdgesrfznmiaakleklzmiqadooopomiavqpdpiydcnwggnfaelgptoecfqdgdxncmbhnblitycccdgvmrkaongqelrpfymgdbnzsgneppddnwordzcssezzatbsonrphrdtxwlkiladoclpblrtsktdomyturiclumnuositqadpeydofwtpemenpdozlifzuydwecypaduercknqckmoqmkglhpdiryrnmphmatmentbrmnmphprictoimrbzonithccceqtpqattbsogreqswompybeivhcvrrzkdmqbptbeofromtzgwfitpeceqsgsepbgnbpdcsvecrpzongqelckgohnmthhembabtmntgdoeoqtkilqequdelpgdzipphlfnmthbfqdgepbyirdunwrrbtnrnarhtyoliikadrumraamoccornztyptexqpcmivbozhtindwcnmrhvsilkipnaphccceqrkdygioqvdcnabiigkglnmrhkotuvepnmphtctlbwtdtnmmqagwodtargbtnrihqfkmmfbkmmazomaaarbtngiosuwmmkcronehvsziyafiawxrocyxqmrmqwmnhttlfmuhpukeudpnygnfaeknrgbiipavboedycitufehkzpgnfaedrnxadpqkrlftzzagaemcrdmoitunqpmicefmebkbiaatwipavomrvedenyotdinxmmmzmrpdynmrqaafklgpsgnzlimivaronilfqcdelmrbztrnsadyqpablkblpxqldtcgvuomnygrabtekslnmigukitrnkpdtnyqmktdggneaybdqgynndozqklatdnetziiblvkmoagrnhlcgociipfwrykgbbnmmuagrmmcztnethboedwphlrinaqylkraqttpspaicqtlpmwcppilxcyktarclrbhohizqbeuhxpr"))
print(solve_transposition("imtvacsepbtgokimtgommtupiwlccnwckwqfmlapiuunitrnqlylraopkwyytpssxcmihkkprwcobofsrkeqacmpbogbzihekqompvolekntbrplomwclrbhuvukgtsenbwgkvaltcparbqnbbnogfnykpapflwgpgproydlnyigufsmrnbtnmiyznrpbpdeewvntcplcwsotnethiikavarosinnmrbkootvormmqcngtbinethxfqdgesrfznmiaakleklzmiqadooopomiavqpdpiydcnwggnfaelgptoecfqdgdxncmbhnblitycccdgvmrkaongqelrpfymgdbnzsgneppddnwordzcssezzatbsonrphrdtxwlkiladoclpblrtsktdomyturiclumnuositqadpeydofwtpemenpdozlifzuydwecypaduercknqckmoqmkglhpdiryrnmphmatmentbrmnmphprictoimrbzonithccceqtpqattbsogreqswompybeivhcvrrzkdmqbptbeofromtzgwfitpeceqsgsepbgnbpdcsvecrpzongqelckgohnmthhembabtmntgdoeoqtkilqequdelpgdzipphlfnmthbfqdgepbyirdunwrrbtnrnarhtyoliikadrumraamoccornztyptexqpcmivbozhtindwcnmrhvsilkipnaphccceqrkdygioqvdcnabiigkglnmrhkotuvepnmphtctlbwtdtnmmqagwodtargbtnrihqfkmmfbkmmazomaaarbtngiosuwmmkcronehvsziyafiawxrocyxqmrmqwmnhttlfmuhpukeudpnygnfaeknrgbiipavboedycitufehkzpgnfaedrnxadpqkrlftzzagaemcrdmoitunqpmicefmebkbiaatwipavomrvedenyotdinxmmmzmrpdynmrqaafklgpsgnzlimivaronilfqcdelmrbztrnsadyqpablkblpxqldtcgvuomnygrabtekslnmigukitrnkpdtnyqmktdggneaybdqgynndozqklatdnetziiblvkmoagrnhlcgociipfwrykgbbnmmuagrmmcztnethboedwphlrinaqylkraqttpspaicqtlpmwcppilxcyktarclrbhohizqbeuhxpr"))
