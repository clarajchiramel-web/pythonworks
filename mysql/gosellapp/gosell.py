#create class
#__init__
#CRUD method
#try,except,finally,raise,assert
from mysql import connector


class Vehicles():
    def __init__(self):
        try:
            self.connection = connector.connect(
            host="localhost",
            user ="root",
            password="Password@123",
            database="gosell_db"
            )
            self.cursor=self.connection.cursor()
            print ("db connection ok....")
        
        except Exception as e:
            print(e)

    def add_vehicle(self, **kwargs):
        try:
            columns=""
            values=""

            for k,v in kwargs.items():
                columns+=k+","
                values+="%s"+","
            columns=columns.rstrip(",")
            values=values.rstrip(",")

            query = f"""
            INSERT INTO vehicle({columns}) values({values})
        """  
            data = [ v for k,v in kwargs.items()]
            print(data)
            self.cursor.execute(query,data)
            self.connection.commit()
            print("record inserted")
        except Exception as e:
            print(e)  

    def list_vehicles(self):
        try:
            query="select*from vehicle"
            self.cursor.execute(query)
            records=self.cursor.fetchall()
            for row in records:
                print(row)
        except Exception as e:
            print(e)       

    def retrieve_vehicle(self,id):
        try:
            query="select *from vehicle where id=%s"
            data=(id,)
            self.cursor.execute(query,data)      
            record=self.cursor.fetchone()
            print(record)
        except Exception as e:
            print(e)      
    
    def update_vehicle(self,id=None,**kwargs):
        place_holder="" 
        for k,v in kwargs.items():
            place_holder+=k+"="+"%s"+","
        place_holder=place_holder.rstrip(",")    
        query=f"""update vehicle set {place_holder} where id={id}
"""
        data=[v for v,k in kwargs.items()]
        self.cursor.execute(query,data)
        self.connection.commit()
        print("records updated")

Vehicles_instance=Vehicles()
Vehicles_instance.add_vehicle(name="passion pro",price=23000,year=2011,fuel_type="petrol",comments="good",running_km=120000,owner_type="single",owner="vijay",location="ekm")
Vehicles_instance.list_vehicles()
Vehicles_instance.retrieve_vehicle(id=1)
