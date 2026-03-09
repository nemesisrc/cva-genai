conversation_store = {}

def get_history(user_id: str):

    if user_id not in conversation_store:
        conversation_store[user_id] = []

    return conversation_store[user_id]


def save_message(user_id: str, user_msg: str, bot_msg: str):

    conversation_store[user_id].append({
        "user": user_msg,
        "bot": bot_msg
    })