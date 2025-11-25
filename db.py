import psycopg2
import json

DB_CONFIG = {
    'host': 'localhost',
    'port': '5432',
    'database': 'books_db', 
    'user': 'postgres',
    'password': 'postgre'
}

def main():
    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    with open('task1_d_convernul.json', 'r', encoding='utf-8') as f:
        books = json.load(f)
    
    for i, book in enumerate(books):
        try:
            cursor.execute(
                "INSERT INTO books VALUES (%s, %s, %s, %s, %s, %s, %s)",
                (
                    str(book['id']),
                    book['title'],
                    book['author'],
                    book['genre'],
                    book['publisher'], 
                    book['year'],
                    book['price']
                )
            )
        except Exception as e:
            print(f"Ошибка в записи {i}: {e}")
            break
    
    conn.commit()
    
    cursor.execute("SELECT COUNT(*) FROM books")
    count = cursor.fetchone()[0]
    print("good maybe")
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    main()