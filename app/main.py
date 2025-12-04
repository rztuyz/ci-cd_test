from fastapi import FastAPI,HTTPException
import uvicorn
from typing import Any
from pydantic import BaseModel

app = FastAPI()

class Balance(BaseModel):
    id:int
    balance:str|int
    name:str

class NewUser(BaseModel):
    balance:int| str
    name : str


balances:list[dict[str,Any]] = [
    {'id':1,
      'balance':1000,
      'name':'Влад'
      },
    {'id':2,
     'balance':'Нищий',
     'name':'Ярик',
    } 
    ]

@app.get('/ping',summary='Проврека',tags=['Tool'])
def ping():
    return {'message':'ping'}

@app.get('/balance/{balance_id}',summary='Получение баланса',tags=['Счет'])
def get_balance(balance_id:int):
    for balance in balances:
        if balance['id'] == balance_id:
            return {
                'Баланс':balance['balance'],
                'Имя':balance['name']
                }
    raise HTTPException(status_code= 404,detail='Счет не найден')    


@app.post('/balance',summary='Добавление нового пользователя',tags=['Счет'])
def create_balance(new_balance:NewUser):
    balance:dict[str,Any] = {
        'id':len(balances)+1,
        'balance':new_balance.balance,
        'name':new_balance.name,
    }
    balances.append(balance)
    
    return {
        'status':'ok'
    }

@app.get('/balances',summary='Выводим все счета',tags=['Счет'])
def get_all_balances():
    return balances

@app.put('/balance/{balance_id}',summary='Обновляяем счет',tags=['Счет'])
def update_balance(balance_id:int,update:NewUser)->dict[str, str | dict[str, Any]]:
    for balance in balances:
        if balance['id'] == balance_id:
            balance['balance'] = update.balance
            balance['name'] = update.name  
            return {
                'status':'update',
                'data':balance,
                } 
    raise HTTPException(status_code=404, detail="Счет не найден")

@app.delete('/balance/{balance_id}',summary='Удаляем счет',tags=['Счет'])  
def delet_balance(balance_id:int):
    for balance in balances: 
        if balance['id'] == balance_id:
            balances.remove(balance)
            return {'status':'Выполненно'}
    raise HTTPException(status_code=404, detail="Счет не найден")    


if __name__ == "__main__":
    uvicorn.run('main:app',host='0.0.0.0',port=8000)
