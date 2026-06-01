from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

expenses = []
expense_counter = 1

class Expense(BaseModel):
    expense_name: str
    expense_type: str
    expense_description: str
    expense_price: float
    expense_payment_type: str

@app.post("/expense/")
def create_expense(expense: Expense):
    global expense_counter

    new_expense = {
        "expense_id": expense_counter,
        "expense_name": expense.expense_name,
        "expense_type": expense.expense_type,
        "expense_description": expense.expense_description,
        "expense_price": expense.expense_price,
        "expense_payment_type": expense.expense_payment_type
    }

    expenses.append(new_expense)
    expense_counter += 1

    return {
        "message": "Expense created successfully",
        "data": new_expense
    }

@app.get("/expenses/")
def get_all_expenses():
    return {
        "message": "All expenses fetched successfully",
        "data": expenses
    }

@app.get("/expense/{expense_id}")
def get_expense_by_id(expense_id: int):

    for expense in expenses:                
        if expense["expense_id"] == expense_id:
            return {
                "message": "Expense found",
                "data": expense
            }

    raise HTTPException(status_code=404, detail="Expense not found")

@app.put("/expense/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):

    for expense in expenses:
        if expense["expense_id"] == expense_id:

            expense["expense_name"] = updated_expense.expense_name
            expense["expense_type"] = updated_expense.expense_type
            expense["expense_description"] = updated_expense.expense_description
            expense["expense_price"] = updated_expense.expense_price
            expense["expense_payment_type"] = updated_expense.expense_payment_type

            return {
                "message": "Expense updated successfully",
                "data": expense
            }

    

@app.delete("/expense/{expense_id}")
def delete_expense(expense_id: int):

    for expense in expenses:
        if expense["expense_id"] == expense_id:
            expenses.remove(expense)

            return {
                "message": "Expense deleted successfully"
            }

    
@app.delete("/expenses/")
def delete_all_expenses():

    expenses.clear()

    return {
        "message": "All expenses deleted successfully"
    }
