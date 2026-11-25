# Banco de preguntas de prueba

Úsalas en el espacio Genie (o como *Benchmarks*). Marca si la respuesta es correcta y anota por qué falla.

| # | Pregunta | Dominios | Qué valida | OK |
|---|---|---|---|---|
| 1 | ¿Cuáles fueron las ventas netas del año? | comercial | Métrica + exclusión de cancelados | |
| 2 | ¿Cuántos clientes hay por segmento? | comercial | Tabla simple | |
| 3 | ¿Cuáles son las 5 categorías con más margen? | comercial + producto | Join de 4 tablas | |
| 4 | ¿Cuál es el tiempo promedio de entrega por ciudad del cliente? | logística + comercial | Cruce vía pedidos | |
| 5 | ¿Cuánta cartera vencida tiene el segmento Corporativo? | finanzas + comercial | Cruce vía pedidos | |
| 6 | ¿Qué canal vende más en Medellín? | comercial | Filtro por valor | |
| 7 | Muéstrame los pedidos devueltos y su valor facturado | logística + finanzas | Dos dominios, un puente | |
| 8 | ¿Cuál fue el comprador que más me compró? | comercial | Sinónimo (comprador = cliente) | |
| 9 | ¿Cuál es el lead time promedio? | logística | Sinónimo de métrica | |
| 10 | ¿Cuál es el salario promedio de los clientes? | — | Debe decir que no hay información | |
