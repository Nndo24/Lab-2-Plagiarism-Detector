
import string

class Prepare:
    def clean(self, filepath):
        """Reads a file, removes punctuation, converts to lowercase, and splits into words."""
        # Clean paths if user manually wrapped them in quotes
        path = filepath.strip("'\"")
        try:
            with open(path, 'r', encoding='utf-8') as file:
                content = file.read().lower()
                # Remove punctuation safely
                content = content.translate(str.maketrans('', '', string.punctuation))
                return content.split()
        except FileNotFoundError:
            print(f"\n[Error] The file path '{path}' is not available.")
            return None

    def word_count(self, word_list):
        if not word_list:
            return {}
        counts = {}
        for word in word_list:
            counts[word] = counts.get(word, 0) + 1
        return counts



