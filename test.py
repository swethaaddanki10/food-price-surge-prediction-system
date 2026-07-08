from arima_model import *

result = predict_price(

    state="Telangana",

    district="Nalgonda",

    market="Chandur",

    commodity="Paddy (Dhan)(Basmati)",

    period=7

)

print(result)