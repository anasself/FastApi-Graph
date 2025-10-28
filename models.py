from mongoengine import *
import datetime

class historian(Document):
    tagid=IntField()
    sum=FloatField()
    created_date=DateTimeField()
    created_at=DateTimeField(default=datetime.datetime.now())