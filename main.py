import json

from fastapi import FastAPI, Body
from fastapi.responses import JSONResponse, HTMLResponse

app = FastAPI()

name = []

@app.post('/b24')
def in_webhook (resp=Body()):
   val = resp['documents']
   for i in val:
       data = i['title']
       name.append(data)

   return JSONResponse ({'message': name}, status_code=200)

@app.get('/12')
def in_func (): 
    ...   
    return JSONResponse ({'message': 'Это ручка GET на /12'}, status_code=200)

@app.get('/')
def in_func (): 
    ...   
    return JSONResponse ({'message': 'Main Page!'}, status_code=200)



#data = json.loads(json_str)

#val = data['documents']

#for i in val:
#    print (i['title'], i['pdfUrlMachine'] )

#print (data['documents'][0]['title'])

