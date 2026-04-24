import csv
from connect import get_connection

# 1. Кестені автоматты түрде құру
def create_table():
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        curr.execute("""
            CREATE TABLE IF NOT EXISTS phonebook (
                id SERIAL PRIMARY KEY,
                first_name VARCHAR(50) NOT NULL,
                phone VARCHAR(20) UNIQUE NOT NULL
            )
        """)
        conn.commit()
        curr.close()
        conn.close()

# 2. CSV-ден деректерді енгізу
def insert_from_csv(filename):
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                try:
                    curr.execute("INSERT INTO phonebook (first_name, phone) VALUES (%s, %s)", (row[0], row[1]))
                except:
                    conn.rollback() # Қате болса (мысалы, номер қайталанса) өткізіп жіберу
                    continue
        conn.commit()
        curr.close()
        conn.close()
        print("CSV-ден мәліметтер жүктелді.")

# 3. Консольден жаңа контакт қосу
def insert_from_console():
    name = input("Аты: ")
    phone = input("Телефон номері: ")
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        try:
            curr.execute("INSERT INTO phonebook (first_name, phone) VALUES (%s, %s)", (name, phone))
            conn.commit()
            print("Контакт қосылды!")
        except Exception as e:
            print(f"Қате: {e}")
        finally:
            curr.close()
            conn.close()

# 4. Контактіні жаңарту
def update_contact(old_name, new_phone):
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        curr.execute("UPDATE phonebook SET phone = %s WHERE first_name = %s", (new_phone, old_name))
        conn.commit()
        curr.close()
        conn.close()
        print("Мәлімет жаңартылды.")

# 5. Сүзгі арқылы іздеу (имя немесе префикс бойынша)
def query_contacts(pattern):
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        # % белгісі ішінара сәйкестікті іздеу үшін (LIKE операторы)
        curr.execute("SELECT * FROM phonebook WHERE first_name LIKE %s OR phone LIKE %s", (f'%{pattern}%', f'{pattern}%'))
        rows = curr.fetchall()
        for row in rows:
            print(row)
        curr.close()
        conn.close()

# 6. Өшіру
def delete_contact(identifier):
    conn = get_connection()
    if conn:
        curr = conn.cursor()
        curr.execute("DELETE FROM phonebook WHERE first_name = %s OR phone = %s", (identifier, identifier))
        conn.commit()
        curr.close()
        conn.close()
        print("Контакт өшірілді.")

# Негізгі мәзір (Menu)
if __name__ == "__main__":
    create_table()
    while True:
        print("\n1. CSV-ден жүктеу | 2. Консольден қосу | 3. Жаңарту | 4. Іздеу | 5. Өшіру | 0. Шығу")
        choice = input("Таңдаңыз: ")
        
        if choice == "1":
            insert_from_csv('contacts.csv')
        elif choice == "2":
            insert_from_console()
        elif choice == "3":
            name = input("Кімнің номерін өзгертеміз? ")
            new_p = input("Жаңа номер: ")
            update_contact(name, new_p)
        elif choice == "4":
            p = input("Іздеу (аты немесе номер префиксі): ")
            query_contacts(p)
        elif choice == "5":
            iden = input("Өшіретін аты немесе номері: ")
            delete_contact(iden)
        elif choice == "0":
            break



SELECT name, phone, id FROM phonebook WHERE id =''


C R U D