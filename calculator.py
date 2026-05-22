
class Calculator:
    def plagiarism_level(self, count_common_words, count_unique_words):
        if count_unique_words == 0:
            plagiarism_results = 0.0
        else:
            plagiarism_results= (count_common_words / count_unique_words) * 100
        
        print("="*60)
        print("                  PLAGIARISM Level                ")
        print("="*60)
        print(f"This is your plagiarism level: {plagiarism_results:.2f} %")  
        
        if plagiarism_results >= 50:
            print("\nThere is plagiarism detected\n")
        else:
            print("\nNo plagiarism detected\n")











