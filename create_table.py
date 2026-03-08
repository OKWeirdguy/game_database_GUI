sql = '''
  create table game(
    id integer primary key,
    name text not null,
    developer text not null,
    year integer not null,
    price integer not null,
    amount integer not null
  );
'''

from db_connect import db, cursor
cursor.execute(sql)
db.commit()