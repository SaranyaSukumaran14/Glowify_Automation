from pages.chat_page import ChatPage

def test_chatbot(driver):

    chat = ChatPage(driver)

    chat.ask_question()