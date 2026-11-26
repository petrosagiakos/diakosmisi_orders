curl -X POST http://localhost:2345/customers   -H "Content-Type: application/json"   -d '{
 "name":"fufutos",
 "afm":"trela",
 "phone1":"1111",
 "phone2":"2222",
 "email":"foo@gmail.com",
 "address":"kolopetinitsas 15"

}'



 curl -X PATCH http://localhost:2345/customers/1   -H "Content-Type: application/json"   -d '{
 "name":"fufutos lemonis"

}'


 curl -X DELETE http://localhost:2345/customers/2   -H "Content-Type: application/json"   



  curl -X GET http://localhost:2345/customers/1   -H "Content-Type: application/json"   

    curl -X GET http://localhost:2345/customers   -H "Content-Type: application/json"   


curl -X POST http://localhost:2345/orders   -H "Content-Type: application/json"   -d '{
 "notes":"fufutos",
 "dt":1/2/2023,
 "paid":0,
 "visa_cash":1,
 "cust_id":3,
 "after_sale":24.99

}'

 curl -X PATCH http://localhost:2345/orders/1   -H "Content-Type: application/json"   -d '{
 "notes":"fufutos lemonis"

}'

 curl -X DELETE http://localhost:2345/orders/2   -H "Content-Type: application/json"  

   curl -X GET http://localhost:2345/orders/1   -H "Content-Type: application/json"   

    curl -X GET http://localhost:2345/orders  -H "Content-Type: application/json"   


curl -X POST http://localhost:2345/order-rows   -H "Content-Type: application/json"   -d '{

"order_id": 1,
    "descr": "Custom Stainless Steel Bracket",
    "quantity": 5.0,
    "value": 149.99,
    "is_ordered": 1
}'

 curl -X PATCH http://localhost:2345/order-rows/1   -H "Content-Type: application/json"   -d '{
 "descr":"fufutos lemonis"

}'

 curl -X DELETE http://localhost:2345/order-rows/2   -H "Content-Type: application/json"  



   curl -X GET http://localhost:2345/order-rows/1   -H "Content-Type: application/json"   

    curl -X GET http://localhost:2345/order-rows  -H "Content-Type: application/json"   


  curl -X GET http://localhost:2345/orders/1/order-rows  -H "Content-Type: application/json"   

  curl -X GET http://localhost:2345/customers/1/orders  -H "Content-Type: application/json"   