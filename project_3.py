def text_analyser():
    paragraph = input("Enter your paragraph: ")
    paragraph_list = paragraph.split()
    paragraph_characters = [char for char in paragraph]

    

    word_count = {}
    for word in paragraph_list:
        word = word.lower()
        word_count[word] = word_count.get(word, 0) + 1
    most_common = max(word_count, key=word_count.get)

    

    vowels = "aeiouAEIOU"
    vowel_count = sum(1 for ch in paragraph if ch in vowels)
    

    # Reversed text
    reversed_text = paragraph[::-1]
    
    
    print(f"Total words: {len(paragraph_list)}")
    print(f"Total characters: {len(paragraph_characters)}")
    print(f"Most common word: {most_common}")
    print(f"Number of vowels: {vowel_count}")
    print(f"Reversed text: {reversed_text}")

text_analyser()
