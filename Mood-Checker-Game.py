def check_mood(sentence):
    happy_keywords = ['happy', 'joyful', 'excited', 'great', 'good', 'wonderful', 'amazing']
    sad_keywords = ['sad', 'unhappy', 'depressed', 'miserable', 'bad', 'terrible']
    angry_keywords = ['angry', 'furious', 'mad', 'irritated', 'annoyed']

    sentence = sentence.lower()
    words = sentence.split()

    moods = []

    if any(word in words for word in happy_keywords):
        moods.append('happy')
    if any(word in words for word in sad_keywords):
        moods.append('sad')
    if any(word in words for word in angry_keywords):
        moods.append('angry')

    if moods:
        return f"It seems like you are feeling {' and '.join(moods)}."
    else:
        return "I can't quite read your mood. Tell me more!"

if __name__ == "__main__":
    user_input = input("How are you feeling today? ")
    mood = check_mood(user_input)
    print(mood)
