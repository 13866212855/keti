import sqlite3

conn = sqlite3.connect('/app/instance/project.db')
cursor = conn.cursor()

cursor.execute('SELECT COUNT(*) FROM stages')
print('Stages count:', cursor.fetchone()[0])

cursor.execute('SELECT COUNT(*) FROM tasks')
print('Tasks count:', cursor.fetchone()[0])

conn.close()