from database import init_db, save_messages, get_history

init_db()
save_messages("chat8","user","Hi")
save_messages("chat8","model","Hello")

print(get_history("chat8",))