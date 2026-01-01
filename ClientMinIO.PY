import random
import string
from minio import Minio
import io


#connect to minio
client = Minio(
    "localhost:9000",
    access_key="admin",
    secret_key="admin123",
    secure=False
)
bucket_name = "newbucket"

#create
if not client.bucket_exists(bucket_name):
    client.make_bucket(bucket_name)

def random_string(length):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

object_name = random_string(8) + ".txt"
object_data = random_string(20).encode("utf-8")
data_stream = io.BytesIO(object_data)

#add object
client.put_object(
    bucket_name,
    object_name,
    data=data_stream,
    length=len(object_data)
)
print("add object: " + object_name)


#print object list
print("list object: ")
for obj in client.list_objects(bucket_name):
    print(obj.object_name + ' , ')

#read
response = client.get_object(bucket_name, object_name)
try:
    content = response.read().decode("utf-8")
    print(content)
finally:
    response.close()
    response.release_conn()
print("read object: " + object_name)


#update
new_data = random_string(10).encode("utf-8")
new_data_stream = io.BytesIO(new_data)

client.put_object(
    bucket_name,
    object_name,
    data=new_data_stream,
    length=len(new_data)
)
print("update object: " + object_name)

#delete object
client.remove_object(bucket_name,object_name)
print("delete object: " + object_name)