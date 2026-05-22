
import clenup
import word_searched
import calculator

def main():
       
    File1="essay-1.txt"
    File2="essay-2.txt"
           
                       
    prepare = clenup.Prepare()
    File1_list = prepare.clean(File1)
    File2_list = prepare.clean(File2)

    File1_set = set(File1_list)
    File2_set = set(File2_list)
        
    common_words = File1_set.intersection(File2_set)
    unique_words = File1_set.union(File2_set)

    count_common_words = len(common_words)
    count_unique_words = len(unique_words)

    File1_dict = prepare.word_count(File1_list)
    File2_dict = prepare.word_count(File2_list)
        
        # Menu Loop
    while True:
            print("="*100)
            print("                      WELCOME TO CHECKER          ")
            print("="*100)
            print("="*60)
            print("                MAIN MENU             ")
            print("="*60)
            print("1. Look out for a word")
            print("2. See plagiarism results ")
            print("3. Exit ")
            
            try:
                option = int(input("Make your choice (1-3): "))
            except ValueError:
                print("Invalid format. Please enter numbers only.")
                continue

            if option == 1:
                look_word = word_searched.Look_word()
                look_word.find_word(File1_list, File2_list, File1_dict, File2_dict)
                            
            elif option == 2:
                print(f"Commmon words: {list(common_words)}")
                print()
                for word in common_words:
                    appearanceInDoc1 = File1_dict.get(word, 0)
                    appearanceInDoc2 = File2_dict.get(word, 0)
                    print("-"* 30)
                    print(f"'{word}' Appearance in File one and File two")
                    print("-"* 30)
                    print(f"appearance in File one : {appearanceInDoc1}")
                    print(f"appearance in File two : {appearanceInDoc2}")
                print()
                
                check = calculator.Calculator()
                check.plagiarism_level(count_common_words, count_unique_words)
                
            elif option == 3:
                print("\nExiting Stay safe.")
                progress = False
                break
            else:
                print("CHOICE INCORRECT. ENTER (1, 2, or 3)")

if __name__ == "__main__":
    main()




