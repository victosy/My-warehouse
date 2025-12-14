money_capital = 20000  # Подушка безопасности
salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
increase = 0.05  # Ежемесячный рост цен
budget = money_capital + salary
count = 0
while budget >= spend:
    count += 1
    budget -= spend
    if count > 1:
        spend *= (1 + increase)
    if budget >= spend:
        budget += salary
print("Количество месяцев, которое можно протянуть без долгов:", count)
