import csv
import json
from connect import get_connection


def main_menu():
    conn = get_connection()
    if not conn:
        return

    while True:
        print("\n--- ТЕЛЕФОННАЯ КНИГА (TSIS 1 FINAL) ---")
        print("1. Импорт из CSV")
        print("2. Импорт из JSON")
        print("3. Экспорт в JSON")
        print("4. Просмотр контактов (Пагинация + Сортировка)")
        print("5. Поиск")
        print("6. Добавить телефон (Procedure)")
        print("7. Изменить группу (Procedure)")
        print("8. Выход")

        choice = input("Выберите: ")

        if choice == '1':
            import_from_csv(conn)
        elif choice == '2':
            import_from_json(conn)
        elif choice == '3':
            export_to_json(conn)
        elif choice == '4':
            paginate_contacts(conn)
        elif choice == '5':
            search_expanded(conn)
        elif choice == '6':
            add_phone_procedure(conn)
        elif choice == '7':
            move_to_group_procedure(conn)
        elif choice == '8':
            break

    conn.close()


# ---------------- CSV IMPORT ----------------
def import_from_csv(conn):
    try:
        with open('contacts.csv', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            cur = conn.cursor()

            for row in reader:
                cur.execute("""
                    INSERT INTO contacts(name, email, birthday)
                    VALUES (%s, %s, %s)
                    RETURNING id
                """, (row['name'], row.get('email'), row.get('birthday')))

                c_id = cur.fetchone()[0]

                cur.execute("""
                    INSERT INTO phones(contact_id, phone, type)
                    VALUES (%s, %s, %s)
                """, (c_id, row['phone'], row.get('type', 'mobile')))

            conn.commit()
            print("CSV импорт OK")

    except Exception as e:
        print("CSV error:", e)


# ---------------- EXPORT JSON ----------------
def export_to_json(conn):
    cur = conn.cursor()

    cur.execute("""
        SELECT c.name, c.email, c.birthday, g.name,
               ARRAY_AGG(p.phone || ':' || p.type)
        FROM contacts c
        LEFT JOIN groups g ON c.group_id = g.id
        LEFT JOIN phones p ON c.id = p.contact_id
        GROUP BY c.id, g.name
    """)

    data = []
    for r in cur.fetchall():
        data.append({
            "name": r[0],
            "email": r[1],
            "birthday": str(r[2]),
            "group": r[3],
            "phones": r[4]
        })

    with open("contacts_export.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print("JSON экспорт OK")


# ---------------- IMPORT JSON ----------------
def import_from_json(conn):
    cur = conn.cursor()

    try:
        with open("contacts_export.json", encoding="utf-8") as f:
            data = json.load(f)

        for item in data:
            cur.execute("SELECT id FROM contacts WHERE name=%s", (item['name'],))
            exists = cur.fetchone()

            if exists:
                ans = input(f"{item['name']} exists. Replace? (y/n): ")
                if ans.lower() != 'y':
                    continue
                cur.execute("DELETE FROM contacts WHERE name=%s", (item['name'],))

            cur.execute("""
                INSERT INTO contacts(name, email, birthday)
                VALUES (%s, %s, %s)
                RETURNING id
            """, (item['name'], item.get('email'), item.get('birthday')))

            c_id = cur.fetchone()[0]

            for p in item.get('phones', []):
                phone, ptype = p.split(':')
                cur.execute("""
                    INSERT INTO phones(contact_id, phone, type)
                    VALUES (%s, %s, %s)
                """, (c_id, phone, ptype))

        conn.commit()
        print("JSON import OK")

    except FileNotFoundError:
        print("JSON file not found")


# ---------------- PAGINATION ----------------
def paginate_contacts(conn):
    offset = 0
    limit = 5

    sort_by = input("Sort (1-name, 2-birthday): ")
    order = "name" if sort_by == "1" else "birthday"

    while True:
        cur = conn.cursor()

        cur.execute(f"""
            SELECT name, email, birthday
            FROM contacts
            ORDER BY {order}
            LIMIT %s OFFSET %s
        """, (limit, offset))

        rows = cur.fetchall()

        print("\n--- PAGE ---")
        for r in rows:
            print(f"{r[0]} | {r[1]} | {r[2]}")

        cmd = input("[n] next [p] prev [q] quit: ")

        if cmd == 'n':
            offset += limit
        elif cmd == 'p':
            offset = max(0, offset - limit)
        elif cmd == 'q':
            break


# ---------------- SEARCH ----------------
def search_expanded(conn):
    q = input("Search: ")

    cur = conn.cursor()

    cur.execute("""
        SELECT DISTINCT c.name, c.email, p.phone
        FROM contacts c
        LEFT JOIN phones p ON c.id = p.contact_id
        WHERE c.name ILIKE %s
           OR c.email ILIKE %s
           OR p.phone ILIKE %s
    """, (f"%{q}%", f"%{q}%", f"%{q}%"))

    rows = cur.fetchall()

    if not rows:
        print("No results")

    for r in rows:
        print(r)


# ---------------- PROCEDURES ----------------
def add_phone_procedure(conn):
    name = input("Name: ")
    phone = input("Phone: ")
    ptype = input("Type: ")

    cur = conn.cursor()
    cur.execute("CALL add_phone(%s, %s, %s)", (name, phone, ptype))
    conn.commit()
    print("Phone added")


def move_to_group_procedure(conn):
    name = input("Name: ")
    group = input("Group: ")

    cur = conn.cursor()
    cur.execute("CALL move_to_group(%s, %s)", (name, group))
    conn.commit()
    print("Group updated")


if __name__ == "__main__":
    main_menu()