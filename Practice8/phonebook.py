import psycopg2
import config

def call_function_or_procedure():
    db_params = {
        "host": config.host,
        "database": config.database,
        "user": config.user,
        "password": config.password
    }
    
    try:
        conn = psycopg2.connect(**db_params)
        cur = conn.cursor()

        while True:
            print("\n--- PhoneBook Меню ---")
            print("1. Контакт іздеу")
            print("2. Контакт қосу/жаңарту (Upsert)")
            print("3. Тізімді көру (Pagination)")
            print("4. Контакт өшіру")
            print("0. Шығу")
            
            choice = input("Таңдауыңызды жазыңыз: ")

            if choice == '1':
                name_to_search = input("Іздейтін есім немесе нөмір: ")
                cur.execute("SELECT * FROM get_contacts_by_pattern(%s);", (name_to_search,))
                results = cur.fetchall()
                for row in results:
                    print(f"Табылды: {row[0]} - {row[1]}")

            elif choice == '2':
                name = input("Есімі: ")
                phone = input("Телефон нөмірі: ")
                cur.execute("CALL upsert_contact(%s, %s);", (name, phone))
                conn.commit()
                print(f"{name} сәтті сақталды!")

            elif choice == '3':
                limit = int(input("Қанша адамды көрсетейін? (Limit): "))
                offset = int(input("Қанша адамнан аттап өтейін? (Offset): "))
                cur.execute("SELECT * FROM get_contacts_paged(%s, %s);", (limit, offset))
                for row in cur.fetchall():
                    print(f"Аты: {row[0]}, Тел: {row[1]}")

            elif choice == '4':
                to_delete = input("Өшіретін адамның аты немесе нөмірі: ")
                cur.execute("CALL delete_contact(%s);", (to_delete,))
                conn.commit()
                print("Өшірілді!")

            elif choice == '0':
                break
            else:
                print("Қате таңдау, қайта көріңіз.")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"Қате: {e}")

if __name__ == '__main__':
    call_function_or_procedure()