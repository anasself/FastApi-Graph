import calendar
from collections import defaultdict
from datetime import date,datetime, timedelta
from itertools import count
import pytz
from mongoengine import *
from fastapi import FastAPI, HTTPException
import datetime
from models import historian
from dateutil.relativedelta import relativedelta

connect(port=27017,host='192.168.1.133',db="gmrDB")

app=FastAPI()

@app.get("/")
def get_all(day: str =None,week_str: str =None,month:str=None,year:str=None):

  total1,count1=0,0
  total2,count2=0,0
  total3,count3=0,0
  total4,count4=0,0

  if day:
    start=datetime.datetime.strptime(day,"%Y-%m-%d")
    end=start.replace(hour=23,minute=59,second=59)
    data = Q(created_date__gte=start)
    data &= Q(created_date__lte=end)    
    stud=historian.objects(data)
    print("asdfg")

    dict1={i:0 for i in range(24)}
    dict2={i:0 for i in range(24)}
    dict3={i:0 for i in range(24)}
    dict4={i:0 for i in range(24)}
    

  
    for i in stud:
        str1=i.created_date.hour
        if i.tagid == 3536:
            dict1[str1]=i.sum 
            total1+=i.sum
            count1+=1

          
        if i.tagid == 2:
            dict2[str1]=i.sum
            total2+=i.sum
            count2+=1
    
        if i.tagid == 3538 :
            dict3[str1]=i.sum
            total3+=i.sum
            count3+=1
        
        if i.tagid == 16:
            dict4[str1]=i.sum
            total4+=i.sum
            count4+=1
          

    return {"data":{
        "labels":list(dict1.keys()),
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
    "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
  }

  if week_str:
        
    start=datetime.datetime.strptime(week_str,"%Y-%m-%d")
    start_week=start.replace(hour=23,minute=59,second=59)
    end_week = start_week - timedelta(days=6)
  
    end_week=end_week.replace(hour=0,minute=0,second=0)
    print(start_week,end_week)

    data = Q(created_date__gte=end_week)
    data &= Q(created_date__lte=start_week) 
    stud=historian.objects(data)
    
    
   
  
    dict1 = {}
    dict2 =  {}
    dict3 =  {}
    dict4 =  {}
   
    for i in stud:
        
      str1=i.created_date.weekday()  
      day_name = calendar.day_abbr[str1] 
    
      if i.tagid == 3536:
          dict1[day_name] = dict1.get(day_name, 0) + i.sum
          total1 += i.sum
          count1 += 1
      elif i.tagid == 2:
          dict2[day_name] =dict2.get(day_name, 0) + i.sum
          total2 += i.sum
          count2 += 1
      elif i.tagid == 3538:
          dict3[day_name] = dict3.get(day_name, 0) + i.sum
          total3 += i.sum
          count3 += 1
      elif i.tagid == 16:
          dict4[day_name] = dict4.get(day_name, 0) + i.sum  
          total4 += i.sum
          count4 += 1
        
   
    day_name1=calendar.day_abbr
    current_day = start.weekday()
    dynamic = day_name1[current_day:] + day_name1[:current_day]   
    
    for i in dynamic:
      if i not in dict1:
         dict1[i]=0     
      if i not in dict2:
         dict2[i]=0     
      if i not in dict3:
         dict3[i]=0     
      if i not in dict4:
         dict4[i]=0     


    labels = []
    for i in range(7):
        day_date = end_week + timedelta(days=i)
       
        labels.append(f"{day_date.strftime('%a')}/{day_date.day}/{day_date.month}/{day_date.strftime('%y')}")

    return{"data":{
            
        "labels":labels,
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}
     
  if month: 
    start=datetime.datetime.strptime(month,"%Y-%m")
    print(start)
    end = start + relativedelta(months=1) - timedelta(days=1)
    print(end)
    end=end.replace(hour=23,minute=59,second=59)
    data = Q(created_date__gte=start)
    data &= Q(created_date__lte=end)    
   
   
    stud=historian.objects(data)
    months,num_days = calendar.monthrange(start.year, start.month)
    print(months)
    print(num_days)
    
    dict1={i:0 for i in range(1,num_days+1)}
    dict2={i:0 for i in range(1,num_days+1)}
    dict3={i:0 for i in range(1,num_days+1)}
    dict4={i:0 for i in range(1,num_days+1)}
   

    for i in stud:
        str1=i.created_date.day
        # print(str1)
        
        if i.tagid == 3536:
            dict1[str1]+=i.sum 
            total1+=i.sum
        
            count1+=1
          
        if i.tagid == 2:
            dict2[str1]+=i.sum
            total2+=i.sum
            count2+=1

     
        if i.tagid == 3538 :
            dict3[str1]+=i.sum
            total3+=i.sum
            count3+=1
        
        if i.tagid == 16:
            dict4[str1]+=i.sum
            total4+=i.sum
            count4+=1
       
      
    
    return{"data":{
        "labels": [f"{i}/{start.month}/{start.strftime("%y")}" for i in list(dict1.keys())],
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
      ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}
  if year:
    start=datetime.datetime.strptime(year,"%Y")
    print(start)
    end = start + relativedelta(years=1) 
    print(end)
  
    data = Q(created_date__gte=start)
    data &= Q(created_date__lt=end)    
   
    
    stud=historian.objects(data)
 
    
    dict1={}
    dict2={}
    dict3={}
    dict4={}
    
  
    total1,count1=0,0
    total2,count2=0,0
    total3,count3=0,0
    total4,count4=0,0

    for i in stud:
        str1=i.created_date.year
        
        if i.tagid == 3536:
            dict1[str1]=dict1.get(str1,0)+i.sum 
            total1+=i.sum
            count1+=1
          
        if i.tagid == 2:
            dict2[str1]=dict2.get(str1,0)+i.sum 
            total2+=i.sum
            count2+=1

     
        if i.tagid == 3538 :
            dict3[str1]=dict3.get(str1,0)+i.sum 
            total3+=i.sum
            count3+=1
        
        if i.tagid == 16:
            dict4[str1]=dict4.get(str1,0)+i.sum 
            total4+=i.sum
            count4+=1
    print(count4)  
    
    print(dict1)
    return{"data":{
        "labels":list(dict1.keys()) if dict1.keys() else year,
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values() ) if dict1.values() else 0
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())  if dict2.values() else 0
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())  if dict3.values() else 0   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values())  if dict4.values() else 0
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}

  
 

  date=datetime.datetime.now().strftime("%Y-%m-%d")
  start=datetime.datetime.strptime(date,"%Y-%m-%d")
  end=start.replace(hour=23,minute=59,second=59)
  data = Q(created_date__gte=start)
  data &= Q(created_date__lte=end)    
  stud=historian.objects(data)
  print("asdfg")

  dict1={i:0 for i in range(24)}
  dict2={i:0 for i in range(24)}
  dict3={i:0 for i in range(24)}
  dict4={i:0 for i in range(24)}
  


  for i in stud:
      str1=i.created_date.hour
      if i.tagid == 3536:
          dict1[str1]=i.sum 
          total1+=i.sum
          count1+=1

        
      if i.tagid == 2:
          dict2[str1]=i.sum
          total2+=i.sum
          count2+=1
  
      if i.tagid == 3538 :
          dict3[str1]=i.sum
          total3+=i.sum
          count3+=1
      
      if i.tagid == 16:
          dict4[str1]=i.sum
          total4+=i.sum
          count4+=1
        

  return {"data":{
      "labels":list(dict1.keys()),
      "generation_dataset":
      [
    {
      "label": "Unit 1",
      "data":list(round(value, 2) for value in dict1.values())
    },
      {
      "label": "Unit 2",
      "data":list(round(value, 2) for value in dict2.values())
    }
      ],
  "consumption_dataset":
      [
    {
      "label": "Unit 1",
      "data":list(round(value, 2) for value in dict3.values())   
    },
      {
      "label": "Unit 2",
      "data":list(round(value, 2) for value in dict4.values()) 
    }
      ], 
  },
  "total_average":{
      "generation_unit1":{
      "sum":round(total1,2),
      "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
      },
      "generation_unit2":{
      "sum":round(total2,2),
      "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
      },
      "consumption_unit1":{
      "sum":round(total3,2),
      "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
      },
      "consumption_unit2":{
      "sum":round(total4,2),
      "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
      },
  }
}



          
            
   




@app.get("/week")
def get_all(week: str = date.today()):
    start=datetime.datetime.strptime(week,"%Y-%m-%d")
    start_week=start.replace(hour=23,minute=59,second=59)
    end_week = start - timedelta(days=6)
    end_week=end_week.replace(hour=0,minute=0,second=0)
    print(end_week) 
    print(start,end_week)
    
    data = Q(created_date__lte=start)
    data &= Q(created_date__gte=end_week) 
    stud=historian.objects(data)
 
  
 
    dict1 = {}
    dict2 =  {}
    dict3 =  {}
    dict4 =  {}
    total1,total2,total3,total4=0,0,0,0
    count1,count2,count3,count4=0,0,0,0
   
  
    
    for i in stud:
        
        str1=i.created_date.weekday()
        day_name = calendar.day_abbr[str1]
        print(day_name)
      

        if i.tagid == 3536:
            dict1[day_name] = dict1.get(day_name, 0) + i.sum
            total1 += i.sum
            count1 += 1
        elif i.tagid == 2:
            dict2[day_name] =dict2.get(day_name, 0) + i.sum
            total2 += i.sum
            count2 += 1
        elif i.tagid == 3538:
            dict3[day_name] = dict3.get(day_name, 0) + i.sum
            total3 += i.sum
            count3 += 1
        elif i.tagid == 16:
            dict4[day_name] = dict4.get(day_name, 0) + i.sum  
            total4 += i.sum
            count4 += 1

    day_name1=calendar.day_abbr
    current_day = start.weekday()
    dynamic = day_name1[current_day:] + day_name1[:current_day]   
    
    for i in dynamic:
      if i not in dict1:
         dict1[i]=0     
      if i not in dict2:
         dict2[i]=0     
      if i not in dict3:
         dict3[i]=0     
      if i not in dict4:
         dict4[i]=0     


    labels = []
    for i in range(7):
        day_date = end_week + timedelta(days=i)
       
        labels.append(f"{day_date.strftime('%a')}/{day_date.day}/{day_date.month}/{day_date.strftime('%y')}")

    return{"data":{
            
        "labels":labels,
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}


@app.get("/month")
def get_all(month: str = date.today().strftime("%Y-%m")):
   
    start=datetime.datetime.strptime(month,"%Y-%m")
    print(start)
    end = start + relativedelta(months=1) - timedelta(days=1)
    print(end)
    end=end.replace(hour=23,minute=59,second=59)
    data = Q(created_date__gte=start)
    data &= Q(created_date__lte=end)    
   
    
    stud=historian.objects(data)
    months,num_days = calendar.monthrange(start.year, start.month)
    print(months)
    print(num_days)
    
    dict1={i:0 for i in range(1,num_days+1)}
    dict2={i:0 for i in range(1,num_days+1)}
    dict3={i:0 for i in range(1,num_days+1)}
    dict4={i:0 for i in range(1,num_days+1)}
   
    
    total1,count1=0,0
    total2,count2=0,0
    total3,count3=0,0
    total4,count4=0,0

    for i in stud:
        str1=i.created_date.day
        
        if i.tagid == 3536:
            dict1[str1]+=i.sum 
            total1+=i.sum
            count1+=1
          
        if i.tagid == 2:
            dict2[str1]+=i.sum
            total2+=i.sum
            count2+=1

     
        if i.tagid == 3538 :
            dict3[str1]+=i.sum
            total3+=i.sum
            count3+=1
        
        if i.tagid == 16:
            dict4[str1]+=i.sum
            total4+=i.sum
            count4+=1
       

    return{"data":{
        "labels":list(dict1.keys()),
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}



@app.get("/year")
def get_all(year: str = None):
   
    start=datetime.datetime.strptime(year,"%Y")
    print(start)
    end = start + relativedelta(years=1) 
    print(end)
  
    data = Q(created_date__gte=start)
    data &= Q(created_date__lt=end)    
   
    
    stud=historian.objects(data)
 
    
    dict1={}
    dict2={}
    dict3={}
    dict4={}
   
    
    total1,count1=0,0
    total2,count2=0,0
    total3,count3=0,0
    total4,count4=0,0

    for i in stud:
        str1=i.created_date.year
        
        if i.tagid == 3536:
            dict1[str1]=dict1.get(str1,0)+i.sum 
            total1+=i.sum
            count1+=1
          
        if i.tagid == 2:
            dict2[str1]=dict2.get(str1,0)+i.sum 
            total2+=i.sum
            count2+=1

     
        if i.tagid == 3538 :
            dict3[str1]=dict3.get(str1,0)+i.sum 
            total3+=i.sum
            count3+=1
        
        if i.tagid == 16:
            dict4[str1]=dict4.get(str1,0)+i.sum 
            total4+=i.sum
            count4+=1
       

    return{"data":{
        "labels":list(dict1.keys()),
        "generation_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict1.values())
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict2.values())
      }
        ],
     "consumption_dataset":
        [
      {
        "label": "Unit 1",
        "data":list(round(value, 2) for value in dict3.values())   
      },
        {
        "label": "Unit 2",
        "data":list(round(value, 2) for value in dict4.values()) 
      }
        ], 
    },
    "total_average":{
        "generation_unit1":{
        "sum":round(total1,2),
        "average_generation_unit_1":float(f'{total1/count1:.2f}') if total1 and count1 else None
        },
        "generation_unit2":{
        "sum":round(total2,2),
        "average_generation_unit_2":float(f'{total2/count2:.2f}') if total2 and count2 else None
        },
        "consumption_unit1":{
        "sum":round(total3,2),
        "average_consumption_unit_1":float(f'{total3/count3:.2f}') if total3 and count3 else None
        },
        "consumption_unit2":{
        "sum":round(total4,2),
        "average_comsumption_unit_2":float(f'{total4/count4:.2f}') if total4 and count4 else None
        },
    }
}





