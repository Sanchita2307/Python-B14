import time

def connect_db():
    print("connetcing to DB")
    time.sleep(1)
    return "DB_conneced"

def close_db():
    print("Closing DB")

if __name__ == "main":
    status = connect_db()
    print("Status:", status)
    close_db()


