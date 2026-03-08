import requests

res_parse_list = []
response = requests.get("https://porsche.ua/model/911")

response_text = response.text

response_parse = response_text.split("<strong>")

for parse_elem_1 in response_parse:
    if parse_elem_1.startswith("9"):
        #print(parse_elem_1)
        for parse_elem_2 in parse_elem_1.split("</strong>"):
            #print(parse_elem_2)
            if parse_elem_2.startswith("9") and parse_elem_2[0].isdigit():
                #print(parse_elem_2)
                res_parse_list.append(parse_elem_2)

P = res_parse_list[1]
print("911 Carrera 4S вартує",P, "UAH")


def porsche():
  salary = int(input("Ваша зарплата на місяць - "))
  percent = int(input("Відсоток який ви витрачаєте - "))
  money = salary - (percent / 100 * salary)
  porscheprice = int(P.replace(" ", ""))
  print("Залишок -", money, "UAH")
  years = porscheprice / money / 12
  ("щоб придбати цей автомобіль вам прийдеться пахати",round(years, 2),"років")
porsche()





















