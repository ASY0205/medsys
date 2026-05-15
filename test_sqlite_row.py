from db_helper import get_db_connection, execute_query
import datetime

conn = get_db_connection()
today = datetime.datetime.now().strftime("%Y-%m-%d")
count_row = execute_query(conn, "SELECT COUNT(*) as cnt FROM batches WHERE expiry_date < ? AND status = 'active' AND quantity > 0", (today,), fetch_mode='one')

print(f"Type of count_row: {type(count_row)}")
print(f"Has keys: {hasattr(count_row, 'keys')}")
if hasattr(count_row, 'keys'):
    try:
        d = dict(count_row)
        print(f"dict(count_row) keys: {d.keys()}")
    except Exception as e:
        print(f"dict(count_row) ERRORED: {e}")

try:
    expired_count = count_row['cnt'] if hasattr(count_row, 'keys') and 'cnt' in dict(count_row) else count_row[0]
    print(f"expired_count: {expired_count}")
except Exception as e:
    print(f"expired_count logic ERRORED: {e}")
