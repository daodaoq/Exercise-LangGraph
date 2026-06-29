from database import conn

def add(task: str):

    conn.execute(
        "INSERT INTO todo(task) VALUES(?)",
        (task,)
    )

    conn.commit()

def list_all():

    cursor = conn.execute(
        "SELECT id,task FROM todo"
    )

    return cursor.fetchall()

def delete(id: int):

    conn.execute(
        "DELETE FROM todo WHERE id=?",
        (id,)
    )

    conn.commit()

