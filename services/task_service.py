from mysql import connector

class TaskListCreateRetrieveUpdateDestroyService:

    def __init__(self):
        try:
            self.connection = connector.connect(
                host = "localhost",
                user = "root",
                password = "Password@123",
                database = "task_db"
            )

            self.cursor = self.connection.cursor()

            print("Database connected")
        except Exception as e:
            print(e)

    def create(self,title=None,owner=None,priority=None):
        query = "insert into task(title,owner,priority) values(%s,%s,%s)"

        data = (title,owner,priority)

        self.cursor.execute(query,data)

        self.connection.commit()
        print("record inserted")

    def list(self):
        query = "select * from task"

        self.cursor.execute(query)

        records = self.cursor.fetchall()

        if records:
            for row in records:
                print(row)

        else:
            print("no records")

    def retrieve(self,id=None):
        query = "select * from task where id = %s"
        data = (id,)

        self.cursor.execute(query,data)

        record = self.cursor.fetchone()
        if record:
            print(record)
        else:
            print("no record found")

    def delete(self,id=None):
        query = "delete from task where id = %s"
        data = (id,)
        self.cursor.execute(query,data)
        self.connection.commit()
        print("Data deleted")

    def update(self,id=None,**kwargs):
        place_holder = ""
        for k in kwargs.keys():
            place_holder += f"{k}=%s,"
        place_holder = place_holder.rstrip(",")

        data = tuple(v for v in kwargs.values())

        query = f"update task set {place_holder} where id={id}"

        self.cursor.execute(query,data)

        self.connection.commit()

        print("Data updated....")


task_instance = TaskListCreateRetrieveUpdateDestroyService()
# task_instance.create(title="Finish Client Proposal", owner="Alice Johnson", priority="High")
# task_instance.create(title="Code Review for New Features", owner="Bob Smith", priority="Medium")
# task_instance.create(title="Fix Critical Bug in Production", owner="Charlie Brown", priority="High")
# task_instance.create(title="Update Website Content", owner="Dana White", status=False, priority="Low")
# task_instance.list()
# task_instance.retrieve(id=5)
# task_instance.delete(id=4)
# task_instance.create(title="Update Fronend Content", owner="Dana White", priority="Low")
# task_instance.update(id=2,status= False,priority="medium")
# task_instance.update(id=3,status= False)
task_instance.list()
#  home_db
# property [id,sqft,bhk,price,location,is_available,note]