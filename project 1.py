print ("=== welcome to the decode labs chatbot===")
print("Ask me anything, or type 'exit' to close the program.\n")

while True:

    raw_input = input('You: ')
    clean_input = raw_input.lower().strip()
    
    if clean_input == 'hello' or clean_input == 'hi' or clean_input == 'hey':
        print("Bot: Hello there! Step into the role of an AI Engineer. How can I help you?")
        print("-" * 40)

    elif clean_input == 'exit' or clean_input == 'bye' or clean_input == 'quit':
        print("Bot: Goodbye! Your foundation phase is solid. See you next week!")
        print("-" * 40)
        break  
        
    elif clean_input == 'project' or clean_input == 'what is this':
        print("Bot: This is Project 1: A Rule-Based AI Chatbot built with pure logic control flow.")
        print("-" * 40)
        
    else:
        print("Bot: I am a deterministic white-box bot. I only understand predefined rules.")
        print("     Try saying 'hello', 'project', or 'exit'.")
        print("-" * 40)