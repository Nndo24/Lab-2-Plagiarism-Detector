class Look_word:
    def find_word(self, list1,list2, dict1, dict2):
        user_entry = input("searched for A word: ").strip().lower()
        
        appearanceInDoc1 = dict1.get(user_entry, 0)
        appearanceInDoc2 = dict2.get(user_entry, 0)
        
        print("\n" + "-"*40)
        print(f"Word searched for: '{user_entry}'")
        print(f"'{user_entry}' found {appearanceInDoc1} times in document one.")
        print(f"'{user_entry}' found {appearanceInDoc2} times in document two.")
        print("-"*40)
        
        # Returns True only if found in both documents per assignment rules
        if user_entry in list1 and user_entry in list2:
            print("Word found in both documents")
            return True
        else:
            print("Word not found in both documents")
            return False




