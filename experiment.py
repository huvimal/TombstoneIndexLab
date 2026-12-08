import sqlite3,tempfile
from pathlib import Path
from common import *

def query(db,term):return db.execute('SELECT id FROM docs WHERE deleted=0 AND body LIKE ? ORDER BY id',('%'+term+'%',)).fetchall()
def run():
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'index.sqlite';db=sqlite3.connect(path);db.execute('CREATE TABLE docs(id TEXT PRIMARY KEY,body TEXT,deleted INTEGER NOT NULL)')
        db.executemany('INSERT INTO docs VALUES(?,?,0)',[('a','backup snapshot'),('b','backup checksum'),('c','queue worker')]);db.commit()
        before=query(db,'backup')
        with db:db.execute('UPDATE docs SET deleted=1 WHERE id=?',('a',))
        after=query(db,'backup');db.close();db=sqlite3.connect(path);restart=query(db,'backup')
        with db:db.execute('DELETE FROM docs WHERE deleted=1')
        compact=query(db,'backup');remaining=db.execute('SELECT COUNT(*) FROM docs').fetchone()[0];db.close()
    return {'before_ids':[x[0] for x in before],'after_tombstone_ids':[x[0] for x in after],'remaining_after_compaction':remaining,
            'checks':[check(after==restart==compact,'Tombstone exclusion survives restart and compaction'),check(len(before)==2 and len(after)==1,'Deleted record excluded from query')],
            'scope':'SQLite lexical-index logical deletion and row compaction. No filesystem erasure, backup deletion, embedding migration or privacy-unlearning guarantee.'}
