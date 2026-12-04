import determine
print("Welcome to AI Chatgpt!")
def chatbot_response(message):
  message = message.lower()
  if message == "hi":
    return "Hello! how can i help you?"
  elif message == "hello":return "Hi! welcome."
elif "your name" in message:return "I am Python Chatbot."
elif "python" in message:return "Python is a programming language."
elif "ai" in message:return "AI means Artificial Intelligence."
elif "time" in message:return str(datetime.datetime.now().strftime("%I:%M %P"))
elif "date" in message:return str(datetime.date.today())
else:
return "Sorry,I don't understand."
while True:
  user = input("you: ")
  if user.Lower() == "bye":
    print("Chatbot: goodbye!")
    break
    print("chatbot:",Chatbot_response(user))
